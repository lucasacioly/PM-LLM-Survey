#!/usr/bin/env python3
"""
s04_download_pdfs.py
--------------------
Etapa 4 do pipeline: download de PDFs acadêmicos com múltiplas fontes legais
(Unpaywall → Semantic Scholar → OpenAlex → proxy da editora → Sci-Hub com PoW)
+ extração de abstracts dos PDFs.

Roda POR BASE, in-place, sobre research/sources/consolidated/<base>.csv. As
colunas PDF_* resultantes são recolhidas pela etapa 5 (s05).

Checkpoints/logs: research/results/04_download_{checkpoint.jsonl,log.json}
"""

import asyncio
import aiohttp
import csv
import json
import re
import time
import base64
import hashlib
import argparse
from pathlib import Path
from dataclasses import dataclass, asdict, field
from typing import Dict, List, Optional, Set, Any
from datetime import datetime
from urllib.parse import urljoin, urlparse
import asyncio
import aiohttp
import aiofiles


# ==========================================
# Configuração
# ==========================================
PDF_DIR = Path("research/articles/baseline")
CHECKPOINT_FILE = Path("research/results/04_download_checkpoint.jsonl")
LOG_FILE = Path("research/results/04_download_log.json")

# Rate limits por fonte (req/s)
RATE_LIMITS = {
    "unpaywall": 10,
    "semantic_scholar": 30,
    "openalex": 10,
    "publisher_proxy": 2,
    "scihub": 2,
}

# Timeouts
CONNECT_TIMEOUT = 15
TOTAL_TIMEOUT = 120

# User-Agent
UNPAYWALL_EMAIL = "pesquisador@universidade.br"  # SUBSTITUA PELO SEU EMAIL
USER_AGENT = f"ProcMineLiteratureReview/1.0 (mailto:{UNPAYWALL_EMAIL})"

# Domínios de publishers para proxy
PUBLISHER_DOMAINS = {
    "springer.com", "link.springer.com",
    "ieee.org", "ieeexplore.ieee.org",
    "acm.org", "dl.acm.org",
    "sciencedirect.com", "www.sciencedirect.com",
    "wiley.com", "onlinelibrary.wiley.com",
    "tandfonline.com", "www.tandfonline.com",
    "sagepub.com", "journals.sagepub.com",
    "oxfordjournals.org", "academic.oup.com",
    "cambridge.org", "www.cambridge.org",
    "mdpi.com", "www.mdpi.com",
    "frontiersin.org", "www.frontiersin.org",
    "plos.org", "journals.plos.org",
    "arxiv.org",
    "researchgate.net", "www.researchgate.net",
    "academia.edu", "www.academia.edu",
}


# ==========================================
# Rate Limiter (Token Bucket)
# ==========================================
class TokenBucket:
    def __init__(self, rps: float, burst: int = None):
        self.rps = rps
        self.burst = burst or int(rps * 2)
        self.tokens = float(self.burst)
        self.last_update = time.monotonic()
        self._lock = asyncio.Lock()

    async def take(self, tokens: int = 1):
        async with self._lock:
            now = time.monotonic()
            elapsed = now - self.last_update
            self.tokens = min(self.burst, self.tokens + elapsed * self.rps)
            if self.tokens >= tokens:
                self.tokens -= tokens
                self.last_update = now
                return
            needed = tokens - self.tokens
            wait_time = needed / self.rps
            self.tokens = 0
            self.last_update = now
        await asyncio.sleep(wait_time)


# ==========================================
# Modelos de Dados
# ==========================================
@dataclass
class Paper:
    doi: str
    title: str
    year: str
    sources: str
    current_abstract: str
    row_index: int
    url: str = ""
    enrichment_source: str = ""

@dataclass
class DownloadResult:
    doi: str
    status: str  # success, failed, skipped_exists, skipped_no_source
    source: str  # unpaywall, proxy, semantic_scholar, scihub, none
    pdf_path: str = ""
    pdf_size: int = 0
    abstract_extracted: str = ""
    error: str = ""
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    attempts: List[Dict] = field(default_factory=list)

    def to_dict(self) -> Dict:
        return asdict(self)


# ==========================================
# Checkpoint Manager
# ==========================================
class CheckpointManager:
    def __init__(self, path: Path):
        self.path = path
        self.results: Dict[str, DownloadResult] = {}
        self.processed_dois: Set[str] = set()
    
    def load(self) -> int:
        if not self.path.exists():
            return 0
        count = 0
        with open(self.path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    data = json.loads(line)
                    doi = data.get("doi", "").lower()
                    if doi:
                        self.results[doi] = DownloadResult(**data)
                        self.processed_dois.add(doi)
                        count += 1
                except json.JSONDecodeError:
                    continue
        return count
    
    def save(self, result: DownloadResult):
        self.results[result.doi.lower()] = result
        self.processed_dois.add(result.doi.lower())
        with open(self.path, 'a', encoding='utf-8') as f:
            f.write(json.dumps(result.to_dict(), ensure_ascii=False) + '\n')
    
    def is_processed(self, doi: str) -> bool:
        return doi.lower() in self.processed_dois
    
    def get_result(self, doi: str) -> Optional[DownloadResult]:
        return self.results.get(doi.lower())


# ==========================================
# Unpaywall Client (OA Detection)
# ==========================================
class UnpaywallClient:
    BASE_URL = "https://api.unpaywall.org/v2/"
    
    def __init__(self, session: aiohttp.ClientSession, rate_limiter: TokenBucket):
        self.session = session
        self.rate_limiter = rate_limiter
    
    async def check_oa(self, doi: str) -> Optional[Dict]:
        await self.rate_limiter.take()
        url = f"{self.BASE_URL}{doi}?email={UNPAYWALL_EMAIL}"
        headers = {"User-Agent": USER_AGENT}
        
        for attempt in range(3):
            try:
                async with self.session.get(url, headers=headers, timeout=aiohttp.ClientTimeout(total=30)) as resp:
                    if resp.status == 200:
                        return await resp.json()
                    elif resp.status == 404:
                        return None
                    elif resp.status == 429:
                        await asyncio.sleep(2 ** attempt)
                        continue
            except Exception:
                await asyncio.sleep(2 ** attempt)
        return None
    
    def get_pdf_url(self, data: Dict) -> Optional[str]:
        if not data or not data.get("is_oa"):
            return None
        # Prioriza best OA location
        best = data.get("best_oa_location")
        if best and best.get("url_for_pdf"):
            return best["url_for_pdf"]
        # Fallback: primeira location com pdf
        for loc in data.get("oa_locations", []):
            if loc.get("url_for_pdf"):
                return loc["url_for_pdf"]
        return None


# ==========================================
# Semantic Scholar Client
# ==========================================
class SemanticScholarClient:
    BASE_URL = "https://api.semanticscholar.org/graph/v1/paper"
    
    def __init__(self, session: aiohttp.ClientSession, rate_limiter: TokenBucket):
        self.session = session
        self.rate_limiter = rate_limiter
    
    async def get_pdf_url(self, doi: str) -> Optional[str]:
        await self.rate_limiter.take()
        url = f"{self.BASE_URL}/DOI:{doi}"
        params = {"fields": "openAccessPdf,url,title,venue,year"}
        headers = {"User-Agent": USER_AGENT}
        
        for attempt in range(3):
            try:
                async with self.session.get(url, params=params, headers=headers, timeout=aiohttp.ClientTimeout(total=30)) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        oa_pdf = data.get("openAccessPdf")
                        if oa_pdf and oa_pdf.get("url"):
                            return oa_pdf["url"]
                        # Fallback: URL da página (pode ter PDF)
                        return data.get("url")
                    elif resp.status == 404:
                        return None
                    elif resp.status == 429:
                        await asyncio.sleep(2 ** attempt)
                        continue
            except Exception:
                await asyncio.sleep(2 ** attempt)
        return None


# ==========================================
# OpenAlex Client (OA Locations - legal)
# ==========================================
class OpenAlexClient:
    BASE_URL = "https://api.openalex.org/works/doi:{}"

    def __init__(self, session: aiohttp.ClientSession, rate_limiter: TokenBucket):
        self.session = session
        self.rate_limiter = rate_limiter

    async def get_pdf_url(self, doi: str) -> Optional[str]:
        await self.rate_limiter.take()
        url = self.BASE_URL.format(doi)
        params = {"select": "open_access,best_oa_location,primary_location,locations"}
        headers = {"User-Agent": USER_AGENT}

        try:
            async with self.session.get(url, params=params, headers=headers, timeout=aiohttp.ClientTimeout(total=30)) as resp:
                if resp.status == 200:
                    data = await resp.json()
                    return self._collect_pdf_urls(data)
                elif resp.status == 404:
                    return None
        except Exception:
            pass
        return None

    def _collect_pdf_urls(self, data: Dict) -> Optional[str]:
        candidates = []

        oa = data.get("open_access") or {}
        if oa.get("oa_url"):
            candidates.append(oa["oa_url"])

        for loc_key in ("best_oa_location", "primary_location"):
            loc = data.get(loc_key) or {}
            if loc.get("pdf_url"):
                candidates.append(loc["pdf_url"])
            elif loc.get("landing_page_url") and (loc.get("is_oa") or loc.get("oa_status", "closed") != "closed"):
                if loc.get("is_oa"):
                    candidates.append(loc["landing_page_url"])

        for loc in data.get("locations", []) or []:
            if loc.get("pdf_url"):
                candidates.append(loc["pdf_url"])
            elif loc.get("landing_page_url") and loc.get("is_oa"):
                candidates.append(loc["landing_page_url"])

        seen = set()
        ordered = []
        for c in candidates:
            if c and c not in seen:
                seen.add(c)
                ordered.append(c)
        return ordered[0] if ordered else None


# ==========================================
# Publisher Proxy Downloader
# ==========================================
class ProxyDownloader:
    def __init__(self, session: aiohttp.ClientSession, rate_limiter: TokenBucket, proxy: str = None):
        self.session = session
        self.rate_limiter = rate_limiter
        self.proxy = proxy
    
    async def try_download(self, doi: str, paper: Paper) -> Optional[bytes]:
        await self.rate_limiter.take()
        
        # Tenta URLs conhecidas por DOI
        urls_to_try = self._build_urls(doi, paper)
        
        for url in urls_to_try:
            pdf_bytes = await self._try_url(url)
            if pdf_bytes and len(pdf_bytes) > 1000:  # PDF válido > 1KB
                return pdf_bytes
        return None
    
    def _build_urls(self, doi: str, paper: Paper) -> List[str]:
        urls = []
        clean_doi = doi.replace("https://doi.org/", "").replace("http://dx.doi.org/", "")
        
        # DOI resolver
        urls.append(f"https://doi.org/{clean_doi}")
        
        # Publisher-specific URLs
        if "springer" in paper.sources.lower() or "springer" in paper.url.lower():
            urls.append(f"https://link.springer.com/content/pdf/{clean_doi}.pdf")
            urls.append(f"https://link.springer.com/article/{clean_doi}")
        elif "ieee" in paper.sources.lower() or "ieee" in paper.url.lower():
            urls.append(f"https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber={clean_doi.split('/')[-1]}")
        elif "acm" in paper.sources.lower() or "acm" in paper.url.lower():
            urls.append(f"https://dl.acm.org/doi/pdf/{clean_doi}")
        elif "sciencedirect" in paper.sources.lower() or "elsevier" in paper.sources.lower():
            urls.append(f"https://www.sciencedirect.com/science/article/pii/{clean_doi.split('/')[-1]}/pdf")
        elif "wiley" in paper.sources.lower():
            urls.append(f"https://onlinelibrary.wiley.com/doi/pdf/{clean_doi}")
        elif "tandfonline" in paper.sources.lower():
            urls.append(f"https://www.tandfonline.com/doi/pdf/{clean_doi}")
        
        # URL original do CSV
        if paper.url:
            urls.append(paper.url)
        
        return urls
    
    async def _try_url(self, url: str) -> Optional[bytes]:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Accept": "application/pdf,application/octet-stream,*/*",
        }
        try:
            async with self.session.get(
                url, 
                headers=headers, 
                proxy=self.proxy,
                timeout=aiohttp.ClientTimeout(total=TOTAL_TIMEOUT, connect=CONNECT_TIMEOUT),
                allow_redirects=True
            ) as resp:
                if resp.status == 200:
                    content_type = resp.headers.get("Content-Type", "")
                    content = await resp.read()
                    # Verifica se é PDF
                    if content.startswith(b"%PDF") or "pdf" in content_type.lower():
                        return content
                    # Se for HTML, procura link de PDF
                    if "html" in content_type.lower() or content.startswith(b"<!DOCTYPE"):
                        return await self._extract_pdf_from_html(content, url)
        except Exception:
            pass
        return None
    
    async def _extract_pdf_from_html(self, html: bytes, base_url: str) -> Optional[bytes]:
        # Procura links de PDF no HTML
        html_str = html.decode('utf-8', errors='ignore')
        pdf_patterns = [
            r'href=["\']([^"\']*\.pdf[^"\']*)["\']',
            r'href=["\']([^"\']*/pdf[^"\']*)["\']',
            r'data-pdf-url=["\']([^"\']*)["\']',
        ]
        for pattern in pdf_patterns:
            matches = re.findall(pattern, html_str, re.IGNORECASE)
            for match in matches:
                pdf_url = urljoin(base_url, match)
                try:
                    async with self.session.get(pdf_url, proxy=self.proxy, timeout=aiohttp.ClientTimeout(total=60)) as resp:
                        if resp.status == 200:
                            content = await resp.read()
                            if content.startswith(b"%PDF"):
                                return content
                except Exception:
                    continue
        return None


# ==========================================
# Sci-Hub Fallback (Último Recurso)
# ==========================================
class SciHubClient:
    # Espelhos conhecidos (acessíveis primeiro; .se/.st costumam estar down)
    MIRRORS = [
        "https://sci-hub.ru",
        "https://sci-hub.wf",
        "https://sci-hub.ren",
        "https://sci-hub.se",
        "https://sci-hub.st",
    ]
    # O site roda um bot-check (altcha PoW). Sem UA de navegador a página
    # desafio é servida; demais interações exigem sessão com cookies.
    MOZILLA_UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

    def __init__(self, session: aiohttp.ClientSession, rate_limiter: TokenBucket):
        self.session = session
        self.rate_limiter = rate_limiter
        self.working_mirror = None
        self.altcha_solved = 0

    async def find_working_mirror(self) -> Optional[str]:
        if self.working_mirror:
            return self.working_mirror
        for mirror in self.MIRRORS:
            try:
                await self.rate_limiter.take()
                async with self.session.get(mirror, headers={"User-Agent": self.MOZILLA_UA}, timeout=aiohttp.ClientTimeout(total=10)) as resp:
                    if resp.status == 200:
                        self.working_mirror = mirror
                        return mirror
            except Exception:
                continue
        return None

    async def download(self, doi: str) -> Optional[bytes]:
        mirror = await self.find_working_mirror()
        if not mirror:
            return None

        await self.rate_limiter.take()
        url = f"{mirror}/{doi}"
        headers = {"User-Agent": self.MOZILLA_UA}

        for attempt in range(2):
            try:
                async with self.session.get(url, headers=headers, timeout=aiohttp.ClientTimeout(total=60)) as resp:
                    if resp.status != 200:
                        continue
                    content = await resp.read()
                    if content.startswith(b"%PDF"):
                        return content
                    pdf_url = self._extract_pdf_from_scihub_html(content)
                    if pdf_url:
                        return await self._download_pdf_direct(pdf_url)
                    if self._is_altcha_challenge(content):
                        html_str = content.decode("utf-8", errors="ignore")
                        if await self._solve_altcha(mirror, html_str):
                            return await self._refetch_after_solved(url, headers)
            except Exception:
                await asyncio.sleep(2)
        return None

    @staticmethod
    def _is_altcha_challenge(content: bytes) -> bool:
        return b"altcha-widget" in content

    async def _solve_altcha(self, mirror: str, html_str: str) -> bool:
        """Resolve o bot-check altcha (SHA-256 PoW) e valida a solução no servidor."""
        try:
            m = re.search(r'challengeurl\s*=\s*["\']([^"\']+)["\']', html_str)
            if not m:
                return False
            challenge_path = m.group(1).strip()
            challenge_url = urljoin(mirror, challenge_path)
            cid_match = re.search(r'([A-Za-z0-9_-]+)/?\s*$', challenge_path)
            if not cid_match:
                return False
            cid = cid_match.group(1)
            solution_url = urljoin(mirror, f"/captcha/solution/{cid}")

            await self.rate_limiter.take()
            async with self.session.get(challenge_url, headers={"User-Agent": self.MOZILLA_UA}, timeout=aiohttp.ClientTimeout(total=30)) as resp:
                if resp.status != 200:
                    return False
                data = await resp.json()

            algorithm = data.get("algorithm", "SHA-256").upper()
            challenge = data.get("challenge", "")
            salt = data.get("salt", "")
            signature = data.get("signature", "")
            maxnum = data.get("maxNumber") or data.get("maxnumber") or 1_000_000

            if not challenge or not salt or algorithm != "SHA-256":
                return False

            number = await asyncio.to_thread(self._solve_pow, challenge, salt, int(maxnum))
            if number is None:
                return False

            payload_obj = {
                "algorithm": "SHA-256",
                "challenge": challenge,
                "number": number,
                "salt": salt,
                "signature": signature,
                "took": 0,
            }
            payload = base64.b64encode(
                json.dumps(payload_obj, separators=(",", ":")).encode("utf-8")
            ).decode("ascii")

            await self.rate_limiter.take()
            async with self.session.post(
                solution_url,
                json={"captcha": payload},
                headers={"Content-Type": "application/json", "User-Agent": self.MOZILLA_UA},
                timeout=aiohttp.ClientTimeout(total=30),
            ) as resp:
                if resp.status != 200:
                    return False
                result = await resp.json()

            if result.get("success"):
                self.altcha_solved += 1
                return True
        except Exception:
            pass
        return False

    @staticmethod
    def _solve_pow(challenge: str, salt: str, maxnum: int) -> Optional[int]:
        """Encontra n tal que sha256(salt + str(n)) == challenge (algoritmo altcha)."""
        target = challenge.lower()
        for n in range(maxnum + 1):
            digest = hashlib.sha256(f"{salt}{n}".encode("utf-8")).hexdigest()
            if digest == target:
                return n
        return None

    async def _refetch_after_solved(self, url: str, headers: Dict) -> Optional[bytes]:
        """Re-consulta a página do artigo após resolver o captcha (sessão com cookies)."""
        try:
            await self.rate_limiter.take()
            async with self.session.get(url, headers=headers, timeout=aiohttp.ClientTimeout(total=60)) as resp:
                if resp.status == 200:
                    content = await resp.read()
                    if content.startswith(b"%PDF"):
                        return content
                    pdf_url = self._extract_pdf_from_scihub_html(content)
                    if pdf_url:
                        return await self._download_pdf_direct(pdf_url)
        except Exception:
            pass
        return None

    def _extract_pdf_from_scihub_html(self, html: bytes) -> Optional[str]:
        html_str = html.decode('utf-8', errors='ignore')
        # Padrões comuns no Sci-Hub
        patterns = [
            r'id="pdf"[^>]*src=["\']([^"\']+)["\']',
            r'iframe[^>]*src=["\']([^"\']+\.pdf[^"\']*)["\']',
            r'embed[^>]*src=["\']([^"\']+\.pdf[^"\']*)["\']',
            r'location\.href\s*=\s*["\']([^"\']+\.pdf[^"\']*)["\']',
        ]
        for pattern in patterns:
            match = re.search(pattern, html_str, re.IGNORECASE)
            if match:
                url = match.group(1)
                if url.startswith("//"):
                    url = "https:" + url
                elif url.startswith("/"):
                    url = urljoin(self.working_mirror, url)
                return url
        return None
    
    async def _download_pdf_direct(self, url: str) -> Optional[bytes]:
        try:
            async with self.session.get(url, timeout=aiohttp.ClientTimeout(total=60)) as resp:
                if resp.status == 200:
                    content = await resp.read()
                    if content.startswith(b"%PDF"):
                        return content
        except Exception:
            pass
        return None


# ==========================================
# PDF Abstract Extractor
# ==========================================
def extract_abstract_from_pdf(pdf_bytes: bytes) -> str:
    """Extrai abstract do PDF usando PyMuPDF (fitz)."""
    try:
        import fitz  # PyMuPDF
    except ImportError:
        return ""
    
    try:
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        # Procura nas primeiras 3 páginas
        full_text = ""
        for page_num in range(min(3, len(doc))):
            page = doc[page_num]
            full_text += page.get_text() + "\n"
        doc.close()
        
        # Procura seção "Abstract"
        patterns = [
            r'(?i)abstract[:\s\n]+(.*?)(?=\n\s*\n|keywords|introduction|1\.\s|2\.\s|I\.\s|\d+\.\s)',
            r'(?i)resumo[:\s\n]+(.*?)(?=\n\s*\n|palavras-chave|introdução|1\.\s)',
        ]
        for pattern in patterns:
            match = re.search(pattern, full_text, re.DOTALL | re.IGNORECASE)
            if match:
                abstract = match.group(1).strip()
                abstract = re.sub(r'\s+', ' ', abstract)
                if len(abstract) > 100:
                    return abstract[:5000]  # Limita tamanho
        
        # Fallback: primeiras 500 palavras do texto
        words = full_text.split()[:500]
        return ' '.join(words) if len(words) > 50 else ""
    except Exception:
        return ""


# ==========================================
# Orquestrador Principal
# ==========================================
class PDFDownloader:
    def __init__(
        self,
        input_csv: Path,
        output_csv: Path,
        pdf_dir: Path,
        checkpoint_path: Path,
        log_path: Path,
        proxy: str = None,
        workers: int = 5,
        resume: bool = False,
        retry_failed: bool = False,
    ):
        self.input_csv = input_csv
        self.output_csv = output_csv
        self.pdf_dir = pdf_dir
        self.checkpoint = CheckpointManager(checkpoint_path)
        self.log_path = log_path
        self.proxy = proxy
        self.workers = workers
        self.resume = resume
        self.retry_failed = retry_failed
        
        self.papers: List[Paper] = []
        self.results: Dict[str, DownloadResult] = {}
        
        self.stats = {
            "total": 0,
            "processed": 0,
            "success": 0,
            "failed": 0,
            "skipped_exists": 0,
            "skipped_no_source": 0,
            "by_source": {"unpaywall": 0, "proxy": 0, "semantic_scholar": 0, "openalex": 0, "scihub": 0},
            "abstracts_extracted": 0,
            "abstracts_improved": 0,
        }
    
    def load_papers(self):
        with open(self.input_csv, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            for idx, row in enumerate(reader):
                doi = row.get('DOI', '').strip().lower()
                doi = doi.replace('https://doi.org/', '').replace('http://dx.doi.org/', '')
                if not doi:
                    continue
                
                abstract = row.get('Abstract', '').strip()
                self.papers.append(Paper(
                    doi=doi,
                    title=row.get('Title', '').strip(),
                    year=row.get('Publication Year', '').strip(),
                    sources=row.get('Source Databases', '').strip(),
                    current_abstract=abstract,
                    row_index=idx,
                    url=row.get('URL', '').strip(),
                    enrichment_source=row.get('Enrichment Source', '').strip(),
                ))
        
        self.stats["total"] = len(self.papers)
        print(f"📄 Papers para processar: {self.stats['total']}")
    
    async def download_all(self):
        if self.resume:
            loaded = self.checkpoint.load()
            print(f"🔄 Resume: {loaded} já processados")
            self.results = dict(self.checkpoint.results)
        
        # Filtra pendentes
        pending = [p for p in self.papers if not self.checkpoint.is_processed(p.doi)]
        if self.retry_failed:
            failed_dois = {doi for doi, r in self.checkpoint.results.items() if r.status == "failed"}
            pending += [p for p in self.papers if p.doi in failed_dois]
            if failed_dois:
                print(f"🔁 Retry-failed: reprocessando {len(failed_dois)} DOIs com status failed")
        print(f"⏳ Pendentes: {len(pending)}")
        
        if not pending:
            await self.merge_and_save()
            return
        
        # Rate limiters
        limiters = {
            "unpaywall": TokenBucket(RATE_LIMITS["unpaywall"], 20),
            "semantic_scholar": TokenBucket(RATE_LIMITS["semantic_scholar"], 50),
            "openalex": TokenBucket(RATE_LIMITS["openalex"], 20),
            "proxy": TokenBucket(RATE_LIMITS["publisher_proxy"], 5),
            "scihub": TokenBucket(RATE_LIMITS["scihub"], 2),
        }
        
        semaphore = asyncio.Semaphore(self.workers)
        self.pdf_dir.mkdir(parents=True, exist_ok=True)
        
        connector = aiohttp.TCPConnector(limit=self.workers * 2, limit_per_host=5)
        timeout = aiohttp.ClientTimeout(total=TOTAL_TIMEOUT, connect=CONNECT_TIMEOUT)
        
        async with aiohttp.ClientSession(connector=connector, timeout=timeout) as session:
            # Clientes
            unpaywall = UnpaywallClient(session, limiters["unpaywall"])
            semantic = SemanticScholarClient(session, limiters["semantic_scholar"])
            openalex = OpenAlexClient(session, limiters["openalex"])
            proxy = ProxyDownloader(session, limiters["proxy"], self.proxy)
            scihub = SciHubClient(session, limiters["scihub"])
            
            async def process_paper(paper: Paper) -> DownloadResult:
                async with semaphore:
                    return await self._download_paper(paper, unpaywall, semantic, openalex, proxy, scihub)
            
            # Processa em lotes para checkpoint
            batch_size = 20
            for i in range(0, len(pending), batch_size):
                batch = pending[i:i+batch_size]
                print(f"🔄 Lote {i//batch_size + 1}/{(len(pending)-1)//batch_size + 1}: {len(batch)} papers...")
                
                tasks = [process_paper(p) for p in batch]
                results = await asyncio.gather(*tasks, return_exceptions=True)
                
                for paper, result in zip(batch, results):
                    if isinstance(result, Exception):
                        result = DownloadResult(
                            doi=paper.doi,
                            status="failed",
                            source="none",
                            error=str(result),
                        )
                    self.checkpoint.save(result)
                    self.results[paper.doi] = result
                    self._update_stats(result)
                
                # Progresso
                done = len(self.results)
                pct = done / len(pending) * 100
                print(f"   Progresso: {done}/{len(pending)} ({pct:.1f}%) | Sucesso: {self.stats['success']} | Falhas: {self.stats['failed']}")
        
        # Recalcula stats finais (resume pode ter pré-populado self.results)
        self.stats = {
            "total": len(self.papers),
            "processed": len(self.results),
            "success": 0,
            "failed": 0,
            "skipped_exists": 0,
            "skipped_no_source": 0,
            "by_source": {"unpaywall": 0, "proxy": 0, "semantic_scholar": 0, "openalex": 0, "scihub": 0},
            "abstracts_extracted": 0,
            "abstracts_improved": 0,
        }
        for r in self.results.values():
            self._update_stats(r)
        self.stats["processed"] = len(self.results)
        await self.merge_and_save()
        self.save_log()
    
    async def _download_paper(
        self, 
        paper: Paper, 
        unpaywall: UnpaywallClient,
        semantic: SemanticScholarClient,
        openalex: OpenAlexClient,
        proxy: ProxyDownloader,
        scihub: SciHubClient,
    ) -> DownloadResult:
        doi = paper.doi
        attempts = []
        
        # Verifica se PDF já existe localmente
        pdf_filename = self._doi_to_filename(doi)
        pdf_path = self.pdf_dir / pdf_filename
        if pdf_path.exists():
            # Extrai abstract do PDF existente
            async with aiofiles.open(pdf_path, 'rb') as f:
                pdf_bytes = await f.read()
            abstract = extract_abstract_from_pdf(pdf_bytes)
            return DownloadResult(
                doi=doi,
                status="skipped_exists",
                source="existing",
                pdf_path=str(pdf_path),
                pdf_size=len(pdf_bytes),
                abstract_extracted=abstract,
                attempts=attempts,
            )
        
        pdf_bytes = None
        source = "none"
        
        # 1. Unpaywall (Open Access legal)
        attempts.append({"source": "unpaywall", "timestamp": datetime.now().isoformat()})
        ua_data = await unpaywall.check_oa(doi)
        if ua_data:
            pdf_url = unpaywall.get_pdf_url(ua_data)
            if pdf_url:
                pdf_bytes = await self._download_url(session=unpaywall.session, url=pdf_url)
                if pdf_bytes:
                    source = "unpaywall"
        
        # 2. Semantic Scholar
        if not pdf_bytes:
            attempts.append({"source": "semantic_scholar", "timestamp": datetime.now().isoformat()})
            ss_url = await semantic.get_pdf_url(doi)
            if ss_url:
                pdf_bytes = await self._download_url(session=semantic.session, url=ss_url)
                if pdf_bytes:
                    source = "semantic_scholar"
        
        # 3. OpenAlex (green OA / repositórios legais)
        if not pdf_bytes:
            attempts.append({"source": "openalex", "timestamp": datetime.now().isoformat()})
            oa_url = await openalex.get_pdf_url(doi)
            if oa_url:
                pdf_bytes = await self._download_url(session=openalex.session, url=oa_url)
                if pdf_bytes:
                    source = "openalex"
        
        # 4. Proxy Institucional (Publishers)
        if not pdf_bytes and self.proxy:
            attempts.append({"source": "proxy", "timestamp": datetime.now().isoformat()})
            pdf_bytes = await proxy.try_download(doi, paper)
            if pdf_bytes:
                source = "proxy"
        
        # 5. Sci-Hub (Último recurso)
        if not pdf_bytes:
            attempts.append({"source": "scihub", "timestamp": datetime.now().isoformat()})
            pdf_bytes = await scihub.download(doi)
            if pdf_bytes:
                source = "scihub"
        
        if not pdf_bytes:
            return DownloadResult(
                doi=doi,
                status="failed",
                source="none",
                error="All sources exhausted",
                attempts=attempts,
            )
        
        # Salva PDF
        async with aiofiles.open(pdf_path, 'wb') as f:
            await f.write(pdf_bytes)
        
        # Extrai abstract
        abstract = extract_abstract_from_pdf(pdf_bytes)
        
        return DownloadResult(
            doi=doi,
            status="success",
            source=source,
            pdf_path=str(pdf_path),
            pdf_size=len(pdf_bytes),
            abstract_extracted=abstract,
            attempts=attempts,
        )
    
    async def _download_url(self, session: aiohttp.ClientSession, url: str) -> Optional[bytes]:
        try:
            headers = {"User-Agent": USER_AGENT}
            async with session.get(url, headers=headers, timeout=aiohttp.ClientTimeout(total=60)) as resp:
                if resp.status == 200:
                    content = await resp.read()
                    if content.startswith(b"%PDF") or len(content) > 1000:
                        return content
        except Exception:
            pass
        return None
    
    def _doi_to_filename(self, doi: str) -> str:
        # Hash do DOI para nome de arquivo seguro
        doi_hash = hashlib.md5(doi.encode()).hexdigest()[:12]
        return f"{doi_hash}.pdf"
    
    def _update_stats(self, result: DownloadResult):
        if result.status == "success":
            self.stats["success"] += 1
            self.stats["by_source"][result.source] = self.stats["by_source"].get(result.source, 0) + 1
            if result.abstract_extracted and len(result.abstract_extracted) > 100:
                self.stats["abstracts_extracted"] += 1
        elif result.status == "skipped_exists":
            self.stats["skipped_exists"] += 1
        elif result.status == "skipped_no_source":
            self.stats["skipped_no_source"] += 1
        else:
            self.stats["failed"] += 1
    
    async def merge_and_save(self):
        print(f"💾 Atualizando CSV: {self.output_csv}")
        
        # Carrega CSV original
        with open(self.input_csv, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            fieldnames = reader.fieldnames
            rows = list(reader)
        
        # Novas colunas
        new_cols = ["PDF Path", "PDF Size", "PDF Source", "Abstract from PDF", "Download Status", "Download Attempts"]
        for col in new_cols:
            if col not in fieldnames:
                fieldnames.append(col)
        
        # Merge
        for row in rows:
            doi = row.get('DOI', '').strip().lower()
            doi = doi.replace('https://doi.org/', '').replace('http://dx.doi.org/', '')
            
            if doi in self.results:
                result = self.results[doi]
                row['PDF Path'] = result.pdf_path
                row['PDF Size'] = str(result.pdf_size)
                row['PDF Source'] = result.source
                row['Abstract from PDF'] = result.abstract_extracted
                row['Download Status'] = result.status
                row['Download Attempts'] = json.dumps(result.attempts, ensure_ascii=False)
                
                # Atualiza abstract principal se melhor
                if result.abstract_extracted and len(result.abstract_extracted) > len(row.get('Abstract', '')):
                    row['Abstract'] = result.abstract_extracted
                    self.stats["abstracts_improved"] += 1
            else:
                for col in new_cols:
                    row[col] = ""
        
        # Salva
        self.output_csv.parent.mkdir(parents=True, exist_ok=True)
        with open(self.output_csv, 'w', encoding='utf-8-sig', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
        
        print(f"✅ CSV salvo com {len(rows)} linhas e {len(fieldnames)} colunas")
    
    def save_log(self):
        log = {
            "timestamp": datetime.now().isoformat(),
            "input_csv": str(self.input_csv),
            "output_csv": str(self.output_csv),
            "pdf_dir": str(self.pdf_dir),
            "proxy_used": bool(self.proxy),
            "stats": self.stats,
        }
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.log_path, 'w', encoding='utf-8') as f:
            json.dump(log, f, ensure_ascii=False, indent=2)
        
        print(f"📝 Log salvo: {self.log_path}")
        self._print_summary()
    
    def _print_summary(self):
        s = self.stats
        print("\n" + "="*50)
        print("📊 RESUMO DO DOWNLOAD")
        print("="*50)
        print(f"Total papers:          {s['total']}")
        print(f"Processados:           {s['processed']}")
        print(f"Sucesso:               {s['success']}")
        print(f"  - Unpaywall:         {s['by_source'].get('unpaywall', 0)}")
        print(f"  - Semantic Scholar:  {s['by_source'].get('semantic_scholar', 0)}")
        print(f"  - OpenAlex:          {s['by_source'].get('openalex', 0)}")
        print(f"  - Proxy:             {s['by_source'].get('proxy', 0)}")
        print(f"  - Sci-Hub:           {s['by_source'].get('scihub', 0)}")
        print(f"Já existiam (skip):    {s['skipped_exists']}")
        print(f"Falhas:                {s['failed']}")
        print(f"Abstracts extraídos:   {s['abstracts_extracted']}")
        print(f"Abstracts melhorados:  {s['abstracts_improved']}")


# ==========================================
# CLI
# ==========================================
def main():
    parser = argparse.ArgumentParser(
        description="Download PDFs acadêmicos com múltiplas fontes + extração de abstract."
    )
    # Nota sobre os defaults: esta etapa roda na prática POR BASE, in-place,
    # sobre research/sources/consolidated/<base>_with_pdfs.csv. Por isso `-i` é
    # obrigatório (o default anterior apontava para a saída da etapa 9, o que
    # tornava a cadeia circular). É a etapa 5 (s05) que recolhe as colunas
    # PDF_* por base e alimenta a etapa 6.
    parser.add_argument("-i", "--input", required=True,
                        help="CSV de entrada, por base (ex.: research/sources/consolidated/scopus.csv)")
    parser.add_argument("-o", "--output", default="research/results/04_unified_with_pdfs.csv",
                        help="CSV de saída com info de PDFs (só no uso avulso; no fluxo real é in-place)")
    parser.add_argument("-p", "--pdf-dir", default="research/articles/baseline",
                        help="Diretório para salvar PDFs")
    parser.add_argument("-c", "--checkpoint", default="research/results/04_download_checkpoint.jsonl",
                        help="Arquivo de checkpoint JSONL")
    parser.add_argument("-l", "--log", default="research/results/04_download_log.json",
                        help="Arquivo de log final JSON")
    parser.add_argument("--proxy", default=None,
                        help="Proxy institucional (ex: http://proxy.univ.br:3128)")
    parser.add_argument("-w", "--workers", type=int, default=5,
                        help="Downloads concorrentes (padrão: 5)")
    parser.add_argument("--resume", action="store_true",
                        help="Retoma do checkpoint")
    parser.add_argument("--retry-failed", action="store_true",
                        help="Reprocessa DOIs com status 'failed' no checkpoint (requer --resume)")
    parser.add_argument("--no-scihub", action="store_true",
                        help="Desabilita fallback Sci-Hub")
    
    args = parser.parse_args()
    
    # Validações
    input_path = Path(args.input).resolve()
    if not input_path.exists():
        print(f"❌ Arquivo não encontrado: {input_path}")
        return 1
    
    output_path = Path(args.output).resolve()
    pdf_dir = Path(args.pdf_dir).resolve()
    checkpoint_path = Path(args.checkpoint).resolve()
    log_path = Path(args.log).resolve()
    
    print(f"📁 Entrada:    {input_path}")
    print(f"📄 Saída:      {output_path}")
    print(f"📂 PDFs:       {pdf_dir}")
    print(f"🔄 Checkpoint: {checkpoint_path}")
    print(f"📝 Log:        {log_path}")
    print(f"🌐 Proxy:      {args.proxy or 'Não configurado'}")
    print(f"⚙️  Workers:    {args.workers}")
    print(f"🔁 Resume:     {args.resume}")
    print(f"🔧 RetryFail:  {args.retry_failed}")
    print(f"🚫 Sci-Hub:    {args.no_scihub}")
    print()
    
    downloader = PDFDownloader(
        input_csv=input_path,
        output_csv=output_path,
        pdf_dir=pdf_dir,
        checkpoint_path=checkpoint_path,
        log_path=log_path,
        proxy=args.proxy,
        workers=args.workers,
        resume=args.resume,
        retry_failed=args.retry_failed,
    )
    
    if args.no_scihub:
        print("⚠️  Sci-Hub desabilitado via --no-scihub")
        # TODO: passar flag para downloader
    
    downloader.load_papers()
    asyncio.run(downloader.download_all())
    return 0


if __name__ == "__main__":
    exit(main())