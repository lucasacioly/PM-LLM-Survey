#!/usr/bin/env python3
"""
s09_enrich_abstracts.py
-----------------------
Etapa 9 do pipeline: enriquecimento paralelo de abstracts via Crossref + OpenAlex.
Recupera abstracts, citation counts e metadados extras para registros sem abstract
(ou sem keywords), com checkpoint/resume e rate limiting.

Saídas:
  - research/results/09_unified_enriched.csv
  - research/results/09_enrichment_checkpoint.jsonl
  - research/results/09_enrichment_log.json
"""

import asyncio
import aiohttp
import csv
import json
import re
import time
import argparse
from pathlib import Path
from dataclasses import dataclass, asdict, field
from typing import Dict, List, Optional, Set, Any
from datetime import datetime
from collections import defaultdict


# ==========================================
# Configuração de Rate Limits
# ==========================================
RATE_LIMITS = {
    "crossref": {"rps": 30, "burst": 50},
    "openalex": {"rps": 50, "burst": 100},
}

CROSSREF_BASE = "https://api.crossref.org/works/"
OPENALEX_BASE = "https://api.openalex.org/works/https://doi.org/"

DEFAULT_TIMEOUT = aiohttp.ClientTimeout(total=30, connect=10)
MAX_RETRIES = 3
CHECKPOINT_INTERVAL = 50


# ==========================================
# Token Bucket Rate Limiter (async-safe)
# ==========================================
class TokenBucket:
    def __init__(self, rps: float, burst: int):
        self.rps = rps
        self.burst = burst
        self.tokens = float(burst)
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
class PaperRecord:
    doi: str
    title: str
    year: str
    sources: str
    original_abstract: str = ""
    row_index: int = -1
    needs_keywords: bool = False

@dataclass
class EnrichmentResult:
    doi: str
    status: str  # success, failed, low_quality
    source: str  # crossref, openalex, original
    abstract: str = ""
    citation_count: int = 0
    reference_count: int = 0
    doc_type: str = ""
    publisher: str = ""
    venue: str = ""
    issn: str = ""
    openalex_concepts: List[Dict] = field(default_factory=list)
    error: str = ""
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())

    def to_dict(self) -> Dict:
        return asdict(self)


# ==========================================
# Parsers de Abstract
# ==========================================
JATS_TAG_PATTERN = re.compile(r'<[^>]+>')
WHITESPACE_PATTERN = re.compile(r'\s+')

def clean_jats_abstract(abstract: str) -> str:
    """Remove tags JATS e normaliza whitespace."""
    if not abstract:
        return ""
    text = JATS_TAG_PATTERN.sub(' ', abstract)
    text = WHITESPACE_PATTERN.sub(' ', text)
    return text.strip()

def parse_inverted_index(inv_index: Dict[str, List[int]]) -> str:
    """Reconstrói texto do inverted index do OpenAlex."""
    if not inv_index:
        return ""
    # Cria lista de (posição, palavra)
    items = []
    for word, positions in inv_index.items():
        for pos in positions:
            items.append((pos, word))
    items.sort(key=lambda x: x[0])
    return ' '.join(word for _, word in items)


# ==========================================
# Cliente Crossref Assíncrono
# ==========================================
class CrossrefClient:
    def __init__(self, session: aiohttp.ClientSession, rate_limiter: TokenBucket):
        self.session = session
        self.rate_limiter = rate_limiter
        self.headers = {
            "User-Agent": "ProcMineLiteratureReview/1.0 (mailto:research@example.com)"
        }

    async def fetch(self, doi: str) -> Optional[Dict]:
        await self.rate_limiter.take()
        url = f"{CROSSREF_BASE}{doi}"
        
        for attempt in range(MAX_RETRIES):
            try:
                async with self.session.get(url, headers=self.headers, timeout=DEFAULT_TIMEOUT) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        return data.get("message", {})
                    elif resp.status == 404:
                        return None
                    elif resp.status == 429:
                        retry_after = int(resp.headers.get("Retry-After", 2 ** attempt))
                        await asyncio.sleep(retry_after)
                        continue
                    elif 500 <= resp.status < 600:
                        await asyncio.sleep(2 ** attempt)
                        continue
                    else:
                        return None
            except asyncio.TimeoutError:
                await asyncio.sleep(2 ** attempt)
            except aiohttp.ClientError:
                await asyncio.sleep(2 ** attempt)
        return None

    def extract(self, msg: Dict) -> EnrichmentResult:
        if not msg:
            return EnrichmentResult(doi="", status="failed", source="crossref", error="No message")
        
        doi = msg.get("DOI", "").lower()
        
        # Abstract
        raw_abstract = msg.get("abstract", "")
        abstract = clean_jats_abstract(raw_abstract) if raw_abstract else ""
        
        # Citation/Reference counts
        citation_count = msg.get("is-referenced-by-count", 0) or 0
        reference_count = msg.get("references-count", 0) or 0
        
        # Document type
        doc_type = msg.get("type", "") or ""
        
        # Publisher
        publisher = msg.get("publisher", "") or ""
        
        # Venue (container-title)
        venue = ""
        containers = msg.get("container-title", [])
        if containers:
            venue = containers[0]
        
        # ISSN
        issn = ""
        issns = msg.get("ISSN", [])
        if issns:
            issn = "; ".join(issns)
        
        status = "success" if abstract and len(abstract) >= 100 else "low_quality"
        
        return EnrichmentResult(
            doi=doi,
            status=status,
            source="crossref",
            abstract=abstract,
            citation_count=citation_count,
            reference_count=reference_count,
            doc_type=doc_type,
            publisher=publisher,
            venue=venue,
            issn=issn,
        )


# ==========================================
# Cliente OpenAlex Assíncrono
# ==========================================
class OpenAlexClient:
    def __init__(self, session: aiohttp.ClientSession, rate_limiter: TokenBucket):
        self.session = session
        self.rate_limiter = rate_limiter

    async def fetch(self, doi: str) -> Optional[Dict]:
        await self.rate_limiter.take()
        url = f"{OPENALEX_BASE}{doi}"
        
        for attempt in range(MAX_RETRIES):
            try:
                async with self.session.get(url, timeout=DEFAULT_TIMEOUT) as resp:
                    if resp.status == 200:
                        return await resp.json()
                    elif resp.status == 404:
                        return None
                    elif resp.status == 429:
                        retry_after = int(resp.headers.get("Retry-After", 2 ** attempt))
                        await asyncio.sleep(retry_after)
                        continue
                    elif 500 <= resp.status < 600:
                        await asyncio.sleep(2 ** attempt)
                        continue
                    else:
                        return None
            except asyncio.TimeoutError:
                await asyncio.sleep(2 ** attempt)
            except aiohttp.ClientError:
                await asyncio.sleep(2 ** attempt)
        return None

    def extract(self, data: Dict) -> EnrichmentResult:
        if not data:
            return EnrichmentResult(doi="", status="failed", source="openalex", error="No data")
        
        doi = data.get("doi", "").replace("https://doi.org/", "").lower()
        
        # Abstract do inverted index
        inv_index = data.get("abstract_inverted_index", {})
        abstract = parse_inverted_index(inv_index) if inv_index else ""
        
        # Citation count
        citation_count = data.get("cited_by_count", 0) or 0
        
        # Reference count (approximated)
        reference_count = data.get("referenced_works_count", 0) or 0
        
        # Document type
        doc_type = data.get("type", "") or ""
        
        # Publisher/venue
        publisher = ""
        venue = ""
        issn = ""
        host_venue = data.get("host_venue", {}) or {}
        if host_venue:
            publisher = host_venue.get("publisher", "") or ""
            venue = host_venue.get("display_name", "") or ""
            issn_list = host_venue.get("issn", []) or []
            if issn_list:
                issn = "; ".join(issn_list)
        
        # Concepts (top 5 by score)
        concepts = data.get("concepts", []) or []
        top_concepts = sorted(
            [{"name": c.get("display_name", ""), "score": c.get("score", 0)} 
             for c in concepts if c.get("display_name")],
            key=lambda x: x["score"], reverse=True
        )[:5]
        
        status = "success" if abstract and len(abstract) >= 100 else "low_quality"
        
        return EnrichmentResult(
            doi=doi,
            status=status,
            source="openalex",
            abstract=abstract,
            citation_count=citation_count,
            reference_count=reference_count,
            doc_type=doc_type,
            publisher=publisher,
            venue=venue,
            issn=issn,
            openalex_concepts=top_concepts,
        )


# ==========================================
# Gerenciador de Checkpoint
# ==========================================
class CheckpointManager:
    def __init__(self, checkpoint_path: Path):
        self.checkpoint_path = checkpoint_path
        self.results: Dict[str, EnrichmentResult] = {}
        self.processed_dois: Set[str] = set()
    
    def load(self) -> int:
        if not self.checkpoint_path.exists():
            return 0
        count = 0
        with open(self.checkpoint_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    data = json.loads(line)
                    doi = data.get("doi", "").lower()
                    if doi:
                        self.results[doi] = EnrichmentResult(**data)
                        self.processed_dois.add(doi)
                        count += 1
                except json.JSONDecodeError:
                    continue
        return count
    
    def save(self, result: EnrichmentResult):
        self.results[result.doi.lower()] = result
        self.processed_dois.add(result.doi.lower())
        with open(self.checkpoint_path, 'a', encoding='utf-8') as f:
            f.write(json.dumps(result.to_dict(), ensure_ascii=False) + '\n')
    
    def is_processed(self, doi: str) -> bool:
        return doi.lower() in self.processed_dois
    
    def get_result(self, doi: str) -> Optional[EnrichmentResult]:
        return self.results.get(doi.lower())


# ==========================================
# Orquestrador de Enriquecimento
# ==========================================
class AbstractEnricher:
    def __init__(
        self,
        input_csv: Path,
        output_csv: Path,
        checkpoint_path: Path,
        log_path: Path,
        workers: int = 10,
        batch_size: int = 100,
        resume: bool = False,
    ):
        self.input_csv = input_csv
        self.output_csv = output_csv
        self.checkpoint_path = checkpoint_path
        self.log_path = log_path
        self.workers = workers
        self.batch_size = batch_size
        self.resume = resume
        
        self.checkpoint = CheckpointManager(checkpoint_path)
        self.papers: List[PaperRecord] = []
        self.enriched: Dict[str, EnrichmentResult] = {}
        
        self.stats = {
            "total": 0,
            "processed": 0,
            "crossref_success": 0,
            "crossref_low_quality": 0,
            "openalex_success": 0,
            "openalex_low_quality": 0,
            "failed": 0,
            "skipped_resume": 0,
            "start_time": None,
            "end_time": None,
        }
    
    def load_papers(self):
        """Carrega CSV e filtra papers sem abstract (ou abstract curto) ou sem keywords."""
        with open(self.input_csv, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            for idx, row in enumerate(reader):
                abstract = row.get('Abstract', '').strip()
                keywords = row.get('Keywords', '').strip()
                doi = row.get('DOI', '').strip().lower()
                doi = doi.replace('https://doi.org/', '').replace('http://dx.doi.org/', '')

                # Alvos: sem abstract (<=50 chars) OU abstract bom mas sem keywords
                needs_abstract = not abstract or len(abstract) <= 50
                needs_keywords = bool(abstract and len(abstract) > 50 and not keywords)

                if needs_abstract or needs_keywords:
                    if doi:
                        self.papers.append(PaperRecord(
                            doi=doi,
                            title=row.get('Title', '').strip(),
                            year=row.get('Publication Year', '').strip(),
                            sources=row.get('Source Databases', '').strip(),
                            original_abstract=abstract,
                            row_index=idx,
                            needs_keywords=needs_keywords,
                        ))
        
        self.stats["total"] = len(self.papers)
        print(f"📄 Papers para enriquecer: {self.stats['total']}")
    
    async def enrich_paper(self, paper: PaperRecord, crossref: CrossrefClient, openalex: OpenAlexClient) -> EnrichmentResult:
        doi = paper.doi

        # Se só falta keywords, prioriza OpenAlex (Crossref não expõe concepts)
        if paper.needs_keywords:
            oa_data = await openalex.fetch(doi)
            if oa_data:
                oa_result = openalex.extract(oa_data)
                oa_result.doi = doi
                if oa_result.openalex_concepts:
                    self.stats["openalex_success"] += 1
                    return oa_result
            # Fallback: Crossref para outros metadados
            msg = await crossref.fetch(doi)
            if msg:
                result = crossref.extract(msg)
                result.doi = doi
                if result.status == "success":
                    self.stats["crossref_success"] += 1
                    return result
            self.stats["failed"] += 1
            return EnrichmentResult(
                doi=doi,
                status="failed",
                source="none",
                error="No OpenAlex concepts found",
            )

        # Tenta Crossref primeiro
        msg = await crossref.fetch(doi)
        if msg:
            result = crossref.extract(msg)
            result.doi = doi
            if result.status == "success":
                self.stats["crossref_success"] += 1
                return result
            elif result.status == "low_quality":
                self.stats["crossref_low_quality"] += 1
                # Tenta OpenAlex como fallback para melhor qualidade
                oa_data = await openalex.fetch(doi)
                if oa_data:
                    oa_result = openalex.extract(oa_data)
                    oa_result.doi = doi
                    if oa_result.status == "success" and len(oa_result.abstract) > len(result.abstract):
                        self.stats["openalex_success"] += 1
                        return oa_result
                return result
        
        # Crossref falhou (404 ou erro) -> tenta OpenAlex
        oa_data = await openalex.fetch(doi)
        if oa_data:
            oa_result = openalex.extract(oa_data)
            oa_result.doi = doi
            if oa_result.status in ("success", "low_quality"):
                self.stats["openalex_success" if oa_result.status == "success" else "openalex_low_quality"] += 1
                return oa_result
        
        # Ambos falharam
        self.stats["failed"] += 1
        return EnrichmentResult(
            doi=doi,
            status="failed",
            source="none",
            error="Not found in Crossref or OpenAlex",
        )
    
    async def run(self):
        self.load_papers()
        
        if self.resume:
            loaded = self.checkpoint.load()
            self.stats["skipped_resume"] = loaded
            # Garante que resultados antigos do checkpoint também sejam mesclados
            self.enriched.update(self.checkpoint.results)
            print(f"🔄 Resume: {loaded} papers já processados no checkpoint")
        
        # Filtra papers já processados
        pending = [p for p in self.papers if not self.checkpoint.is_processed(p.doi)]
        print(f"⏳ Pendentes: {len(pending)}")
        
        if not pending:
            print("✅ Todos já processados!")
            await self.merge_and_save()
            return
        
        self.stats["start_time"] = datetime.now().isoformat()
        
        # Rate limiters
        crossref_limiter = TokenBucket(RATE_LIMITS["crossref"]["rps"], RATE_LIMITS["crossref"]["burst"])
        openalex_limiter = TokenBucket(RATE_LIMITS["openalex"]["rps"], RATE_LIMITS["openalex"]["burst"])
        
        # Semaphore para limitar concorrência
        semaphore = asyncio.Semaphore(self.workers)
        
        async with aiohttp.ClientSession(timeout=DEFAULT_TIMEOUT) as session:
            crossref_client = CrossrefClient(session, crossref_limiter)
            openalex_client = OpenAlexClient(session, openalex_limiter)
            
            async def process_with_sem(paper: PaperRecord):
                async with semaphore:
                    return await self.enrich_paper(paper, crossref_client, openalex_client)
            
            # Processa em lotes
            for i in range(0, len(pending), self.batch_size):
                batch = pending[i:i + self.batch_size]
                print(f"🔄 Lote {i//self.batch_size + 1}/{(len(pending)-1)//self.batch_size + 1}: {len(batch)} papers...")
                
                tasks = [process_with_sem(p) for p in batch]
                results = await asyncio.gather(*tasks, return_exceptions=True)
                
                for paper, result in zip(batch, results):
                    if isinstance(result, Exception):
                        result = EnrichmentResult(
                            doi=paper.doi,
                            status="failed",
                            source="none",
                            error=str(result),
                        )
                    self.checkpoint.save(result)
                    self.enriched[paper.doi] = result
                    self.stats["processed"] += 1
                
                # Progress
                pct = self.stats["processed"] / len(pending) * 100
                print(f"   Progresso: {self.stats['processed']}/{len(pending)} ({pct:.1f}%)")
        
        self.stats["end_time"] = datetime.now().isoformat()
        await self.merge_and_save()
        self.save_log()
    
    async def merge_and_save(self):
        """Merge resultados enriquecidos no CSV original."""
        print(f"💾 Salvando CSV enriquecido em: {self.output_csv}")
        
        # Carrega todos os dados originais
        with open(self.input_csv, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            fieldnames = reader.fieldnames
            all_rows = list(reader)
        
        # Adiciona novas colunas
        new_columns = [
            "Citation Count (API)",
            "Reference Count (API)",
            "Document Type (API)",
            "Publisher (API)",
            "Venue (API)",
            "ISSN (API)",
            "OpenAlex Concepts",
            "Enrichment Source",
        ]
        for col in new_columns:
            if col not in fieldnames:
                fieldnames.append(col)
        
        # Enriquece linhas
        doi_to_result = {k.lower(): v for k, v in self.enriched.items()}
        
        for row in all_rows:
            doi = row.get('DOI', '').strip().lower()
            doi = doi.replace('https://doi.org/', '').replace('http://dx.doi.org/', '')
            
            if doi in doi_to_result:
                result = doi_to_result[doi]
                # Atualiza abstract se melhor
                original_abs = row.get('Abstract', '').strip()
                if result.abstract and len(result.abstract) > len(original_abs):
                    row['Abstract'] = result.abstract
                # Adiciona campos extras
                row['Citation Count (API)'] = str(result.citation_count) if result.citation_count else ""
                row['Reference Count (API)'] = str(result.reference_count) if result.reference_count else ""
                row['Document Type (API)'] = result.doc_type
                row['Publisher (API)'] = result.publisher
                row['Venue (API)'] = result.venue
                row['ISSN (API)'] = result.issn
                row['OpenAlex Concepts'] = json.dumps(result.openalex_concepts, ensure_ascii=False) if result.openalex_concepts else ""
                row['Enrichment Source'] = result.source
                # Se não há keywords e OpenAlex trouxe concepts, usa nomes dos concepts
                if not row.get('Keywords', '').strip() and result.openalex_concepts:
                    names = [c["name"] for c in result.openalex_concepts if c.get("name")]
                    if names:
                        row['Keywords'] = "; ".join(names)
            else:
                # Paper já tinha abstract bom
                for col in new_columns:
                    if col not in row:
                        row[col] = ""
                row['Enrichment Source'] = "original"
        
        # Salva
        self.output_csv.parent.mkdir(parents=True, exist_ok=True)
        with open(self.output_csv, 'w', encoding='utf-8-sig', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(all_rows)
        
        print(f"✅ CSV salvo com {len(all_rows)} linhas e {len(fieldnames)} colunas")
    
    def save_log(self):
        """Salva log final de enriquecimento."""
        log = {
            "timestamp": datetime.now().isoformat(),
            "input_csv": str(self.input_csv),
            "output_csv": str(self.output_csv),
            "checkpoint_file": str(self.checkpoint_path),
            "stats": self.stats,
            "duration_seconds": 0,
        }
        
        if self.stats["start_time"] and self.stats["end_time"]:
            start = datetime.fromisoformat(self.stats["start_time"])
            end = datetime.fromisoformat(self.stats["end_time"])
            log["duration_seconds"] = (end - start).total_seconds()
        
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.log_path, 'w', encoding='utf-8') as f:
            json.dump(log, f, ensure_ascii=False, indent=2)
        
        print(f"📝 Log salvo em: {self.log_path}")
        self.print_summary()
    
    def print_summary(self):
        s = self.stats
        print("\n" + "="*50)
        print("📊 RESUMO DO ENRIQUECIMENTO")
        print("="*50)
        print(f"Total papers alvo:        {s['total']}")
        print(f"Processados (nova exec):  {s['processed']}")
        print(f"Pulados (resume):         {s['skipped_resume']}")
        print(f"Crossref sucesso:         {s['crossref_success']}")
        print(f"Crossref baixa qualidade: {s['crossref_low_quality']}")
        print(f"OpenAlex sucesso:         {s['openalex_success']}")
        print(f"OpenAlex baixa qualidade: {s['openalex_low_quality']}")
        print(f"Falhas totais:            {s['failed']}")
        total_ok = s['crossref_success'] + s['crossref_low_quality'] + s['openalex_success'] + s['openalex_low_quality']
        print(f"Taxa de sucesso:          {total_ok}/{s['total']} ({total_ok/s['total']*100:.1f}%)")
        if s.get('duration_seconds'):
            print(f"Duração:                  {s['duration_seconds']:.1f}s")


# ==========================================
# CLI
# ==========================================
def main():
    parser = argparse.ArgumentParser(
        description="Etapa 9: enriquece abstracts via Crossref + OpenAlex (paralelo, com checkpoint/resume)."
    )
    parser.add_argument("-i", "--input", default="research/results/08_unified_filtered.csv",
                        help="CSV de entrada (padrão: research/results/08_unified_filtered.csv, saída da etapa 8)")
    parser.add_argument("-o", "--output", default="research/results/09_unified_enriched.csv",
                        help="CSV de saída enriquecido (padrão: research/results/09_unified_enriched.csv)")
    parser.add_argument("-c", "--checkpoint", default="research/results/09_enrichment_checkpoint.jsonl",
                        help="Arquivo de checkpoint JSONL (padrão: research/results/09_enrichment_checkpoint.jsonl)")
    parser.add_argument("-l", "--log", default="research/results/09_enrichment_log.json",
                        help="Arquivo de log final JSON (padrão: research/results/09_enrichment_log.json)")
    parser.add_argument("-w", "--workers", type=int, default=10,
                        help="Tasks concorrentes (padrão: 10)")
    parser.add_argument("-b", "--batch-size", type=int, default=100,
                        help="Tamanho do lote para checkpoint (padrão: 100)")
    parser.add_argument("--resume", action="store_true",
                        help="Retoma do checkpoint existente")
    
    args = parser.parse_args()
    
    input_path = Path(args.input).resolve()
    output_path = Path(args.output).resolve()
    checkpoint_path = Path(args.checkpoint).resolve()
    log_path = Path(args.log).resolve()
    
    if not input_path.exists():
        print(f"❌ Arquivo não encontrado: {input_path}")
        return 1
    
    print(f"📁 Entrada:  {input_path}")
    print(f"📄 Saída:    {output_path}")
    print(f"🔄 Checkpoint: {checkpoint_path}")
    print(f"📝 Log:      {log_path}")
    print(f"⚙️  Workers:  {args.workers}")
    print(f"📦 Batch:    {args.batch_size}")
    print(f"🔁 Resume:   {args.resume}")
    print()
    
    enricher = AbstractEnricher(
        input_csv=input_path,
        output_csv=output_path,
        checkpoint_path=checkpoint_path,
        log_path=log_path,
        workers=args.workers,
        batch_size=args.batch_size,
        resume=args.resume,
    )
    
    asyncio.run(enricher.run())
    return 0


if __name__ == "__main__":
    exit(main())