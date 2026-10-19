#!/usr/bin/env python3
# research/scripts/s15_aggregate_screening_decisions.py
"""
s15_aggregate_screening_decisions.py
==================================
Etapa 15 do pipeline: consolida a **decisão de triagem manual** registrada
na etapa 14 em `research/results/14_revisados/` nos três arquivos finais do
fluxo PRISMA, em `research/results/15_finais/`.

Contexto do pipeline
--------------------
Cada CSV de `14_revisados/` é um recorte por categoria de divergência entre os
dois filtros automáticos (termos × semântica). Nenhum deles exclui nada por
si só: eles existem apenas para organizar a leitura do revisor humano. O
revisor annotate cada linha com uma decisão, e é ESSA decisão — não o scores
automático — que define o desfecho do registro no screening.

    research/results/12_unified_categories.csv     (etapa 12)
            │
            ▼
    research/results/13_screening/   recortes automáticos (nada excluído)
            │  ETAPA 14 — revisão humana ► coluna de decisão (0 / 1 / 2)
            ▼
    research/results/14_revisados/   os 4 arquivos revisados (manuais)
            │  este script
            ▼
    research/results/15_finais/      os 3 arquivos finais + decision_report.json

Escala de decisão (coluna de decisão dos CSVs revisados)
--------------------------------------------------------
    0  = REJEITADO     — fora do escopo; registro excluído no screening
    1  = INDECISO      — ainda não decidido; requer nova triagem
    2  = APROVADO      — triagem de título/resumo aprovada; segue para
                         análise de full text

Observações importantes sobre os arquivos de entrada
---------------------------------------------------
1. **O nome da coluna de decisão não é uniforme.** A revisão foi feita em
   planilhas separadas e cada arquivo recebeu um cabeçalho ligeiramente
   diferente:

       Revisão Pareada - Aprovados.csv        -> "Accepted?"
       Revisão Pareada - Semântico Rejeitou.csv -> "Accept?"
       Revisão Pareada - Rejeitados.csv        -> "Rejected?"
       Revisão Pareada - Termos Rejeitou.csv   -> "Rejected?"

   As quatro colunas usam a **mesma escala 0/1/2** confirmada pelo revisor
   (ver `DECISION_COLUMN_OVERRIDES` e a checagem de sanidade do relatório).
   `DECISION_COLUMN_OVERRIDES` é a fonte de verdade explícita: o mapeamento
   fica declarado no código, é auditável e pode ser corrigido aqui caso uma
   nova planilha traga outro cabeçalho. Só se o nome não estiver mapeado é que
   o script cai no palpite automático (`detect_decision_column`).

2. **Nenhuma linha é descartada.** Os 200 registros do `annotated_master.csv`
   (200 = 138 + 50 + 1 + 11, os quatro recortes de `13_screening/`) devem
   aparecer exatamente uma vez na saída. O script verifica isso e grava o
   resultado em `decision_report.json`; divergências são reportadas, não
   silenciosamente aceitas.

3. As colunas originais são preservadas integralmente. O script apenas
   acrescentar três colunas de proveniência/decisão no final de cada linha:
   `Screening Decision`, `Screening Decision Label` e `Screening Source File`.

Saídas (em `--out-dir`)
-----------------------
    01_approved_full_text.csv   decisão 2  — 84 linhas (vão para full text)
    02_undecided.csv            decisão 1  — 47 linhas (revisar)
    03_rejected.csv             decisão 0  — 69 linhas (excluídos)
    decision_report.json       contagens por desfecho, por arquivo de origem,
                               detalhamento da checagem de integridade

Uso
---
    # execução padrão (usa os caminhos do repositório)
    python research/scripts/s15_aggregate_screening_decisions.py

    # explicitando entradas/saídas
    python research/scripts/s15_aggregate_screening_decisions.py \
        --input-dir research/results/14_revisados \
        --out-dir   research/results/15_finais \
        --master    research/results/13_screening/annotated_master.csv

    # preservando a ordem original das linhas (sem ordenar por ano)
    python research/scripts/s15_aggregate_screening_decisions.py --sort none
"""

from __future__ import annotations

import argparse
import json
import re
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

import csv

# ---------------------------------------------------------------------------
# Escala de decisão
# ---------------------------------------------------------------------------
# Números follow a convenção do revisor nas planilhas. `ACCEPTED = 2` é o
# desfecho que alimenta a triagem de full text described no PRISMA.

REJECTED = 0   # 0 — rejeitado na triagem
UNDECIDED = 1  # 1 — ainda não se sabe
ACCEPTED = 2   # 2 — aprovado para análise de full text

DECISION_LABELS = {
    REJECTED: "Rejected",
    UNDECIDED: "Undecided",
    ACCEPTED: "Approved for full text",
}

# Colunas acrescentadas pelo script (sempre ao final da linha).
DECISION_COL = "Screening Decision"
LABEL_COL = "Screening Decision Label"
SOURCE_COL = "Screening Source File"

# ---------------------------------------------------------------------------
# Mapeamento explícito arquivo -> coluna de decisão
# ---------------------------------------------------------------------------
# Fonte de verdade auditável: evita depender de palpite de nome de coluna.
# Se um arquivo de entrada mudar de cabeçalho, corrija aqui.
DECISION_COLUMN_OVERRIDES = {
    "Revisão Pareada - Aprovados.csv": "Accepted?",
    "Revisão Pareada - Semântico Rejeitou.csv": "Accept?",
    "Revisão Pareada - Rejeitados.csv": "Rejected?",
    "Revisão Pareada - Termos Rejeitou.csv": "Rejected?",
}

# Nomes de saída. O prefixo numérico indica a ordem de uso no PRISMA
# (1 = o que segue para full text, 2 = pendente, 3 = excluído).
OUTPUT_FILES = {
    ACCEPTED: "01_approved_full_text.csv",
    UNDECIDED: "02_undecided.csv",
    REJECTED: "03_rejected.csv",
}

# Caminhos padrão, resolvidos a partir da raiz do repositório para que o script
# funcione independente do diretório de trabalho atual.
REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT_DIR = REPO_ROOT / "research" / "results" / "14_revisados"
DEFAULT_OUT_DIR = REPO_ROOT / "research" / "results" / "15_finais"
DEFAULT_MASTER_CSV = (
    REPO_ROOT / "research" / "results" / "13_screening" / "annotated_master.csv"
)


# ---------------------------------------------------------------------------
# Normalização
# ---------------------------------------------------------------------------
def clean_title(text: str) -> str:
    """
    Normaliza um título para servir de chave de identidade entre arquivos.

    Remove acentos, pontuação e caixa, colapsa espaços. É a mesma
    normalização usada em `pair_review_compare_csv_results.py`, aqui com a
    finalidade de reconciliar as saídas com o `annotated_master.csv`
    (52 dos 200 registros não têm DOI, então o título é a única chave
    confiável).
    """
    if not text:
        return ""
    text = unicodedata.normalize("NFD", text)
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    text = re.sub(r"[^a-z0-9\s]", " ", text.lower())
    return " ".join(text.split())


def clean_doi(doi: str) -> str:
    """Normaliza um DOI (minúsculo, sem prefixo de URL) para comparação."""
    if not doi:
        return ""
    doi = doi.strip().lower()
    doi = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:)", "", doi)
    return doi.strip("/")


def normalize_decision(raw: str) -> int | None:
    """
    Converte o texto bruto da célula de decisão no código 0/1/2.

    Aceita as grafias que aparecem de fato nas planilhas ("0", "1", "2") e
    algumas variantes tolerantes a erro de digitação/idioma ("Sim"/"Yes" -> 2,
    "Não"/"No" -> 0, "2.0" -> 2). Retorna None quando o valor é irreconhecível
    ou está vazio, para que o chamador decida a política (aqui: tratar como
    indeciso e reportar).
    """
    if raw is None:
        return None

    value = str(raw).strip().strip(".").strip()
    if not value:
        return None

    # Valores numéricos, inclusive Notação do Excel ("2", "2.0", " 2 ").
    if re.fullmatch(r"[012](?:\.0+)?", value):
        return int(value[0])

    lowered = value.lower()
    if lowered in {"2", "a", "aprovado", "aprovada", "aceito", "sim", "yes", "y"}:
        return ACCEPTED
    if lowered in {"0", "n", "nao", "não", "rejeitado", "rejeitada", "no"}:
        return REJECTED
    if lowered in {"1", "i", "indeciso", "indecisa", "talvez", "maybe", "?"}:
        return UNDECIDED

    return None


def detect_decision_column(fieldnames: list[str]) -> str | None:
    """
    Palpite de fallback para o nome da coluna de decisão.

    Só é usado quando o arquivo não está em `DECISION_COLUMN_OVERRIDES`.
    Procura um cabeçalho que combine um termo de decisão ("accept"/"accept"/
    "reject"/"rejeit") com um marcador de decisão ("?"), cobrindo tanto o
    inglês quanto o português. Retorna None se nada parecer uma coluna de
    decisão — nesse caso o script avisa em vez de inventar um desfecho.
    """
    if not fieldnames:
        return None

    lowered = {col.lower(): col for col in fieldnames if col}
    for keyword in ("accept", "rejeit", "aprov"):
        for col_lower, col in lowered.items():
            if keyword in col_lower and "?" in col_lower:
                return col
    return None


# ---------------------------------------------------------------------------
# Leitura das entradas
# ---------------------------------------------------------------------------
def read_source_csv(path: Path) -> tuple[list[str], list[dict]]:
    """
    Lê um CSV revisado preservando as células como texto.

    `utf-8-sig` remove o BOM de arquivos exportados de planilha; `keep_default_na`
    desliga a conversão de "NA"/"" para NaN, que é o mecanismo padrão do pandas
    e corromperia campos textuais (títulos com "NA", por exemplo).
    """
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            return [], []
        return list(reader.fieldnames), [dict(r) for r in reader]


def load_records(input_dir: Path) -> tuple[list[dict], list[str], list[dict]]:
    """
    Carrega todos os CSVs de `14_revisados/` e resolve a coluna de decisão de cada um.

    Retorna:
        records  — dicionários de linha + metadados de decisão/proveniência
        columns  — cabeçalho canônico de saída (união das colunas de entrada)
        warnings — problemas encontrados (coluna não reconhecida, valor inválido)
    """
    if not input_dir.is_dir():
        raise SystemExit(f"Diretório de entrada não encontrado: {input_dir}")

    csv_files = sorted(
        p for p in input_dir.glob("*.csv")
        # Ignora qualquer saída anterior deste script, caso o diretório de
        # entrada e o de saída sejam o mesmo.
        if p.name not in set(OUTPUT_FILES.values())
    )
    if not csv_files:
        raise SystemExit(f"Nenhum CSV encontrado em: {input_dir}")

    records: list[dict] = []
    warnings: list[dict] = []
    all_columns: list[str] = []

    for path in csv_files:
        fieldnames, rows = read_source_csv(path)
        if not fieldnames:
            warnings.append({"file": path.name, "issue": "CSV sem cabeçalho"})
            continue

        # 1) Coluna de decisão: mapeamento explícito > palpite automático.
        decision_col = DECISION_COLUMN_OVERRIDES.get(path.name)
        if decision_col and decision_col not in fieldnames:
            warnings.append({
                "file": path.name,
                "issue": f"coluna declarada '{decision_col}' ausente; usando detecção automática",
            })
            decision_col = None
        if not decision_col:
            decision_col = detect_decision_column(fieldnames)
            if decision_col:
                warnings.append({
                    "file": path.name,
                    "issue": f"coluna de decisão detectada automaticamente: '{decision_col}'",
                })
        if not decision_col:
            warnings.append({
                "file": path.name,
                "issue": ("nenhuma coluna de decisão reconhecida — TODAS as linhas "
                          "deste arquivo foram tratadas como indecisas (1)"),
            })

        # 2) União dos cabeçalhos. Os nomes de coluna ainda não vistos entram na
        # ordem da primeira ocorrência, para que a união de arquivos com
        # cabeçalhos diferentes não embaralhe a ordem das colunas.
        #
        # A coluna de decisão original ("Accepted?" / "Accept?" / "Rejected?")
        # é EXCLUÍDA da união: seu conteúdo é idêntico a `Screening Decision`
        # e, como cada arquivo recebeu um nome diferente, mantê-la produziria
        # duas colunas praticamente vazias na saída. Nenhum dado se perde — o
        # valor continua em `Screening Decision`, e `Screening Source File`
        # registra de qual arquivo (e portanto de qual cabeçalho) a linha veio.
        for col in fieldnames:
            if col != decision_col and col not in all_columns:
                all_columns.append(col)

        for idx, row in enumerate(rows):
            raw = row.get(decision_col, "") if decision_col else ""
            code = normalize_decision(raw)

            # Política de segurança: um valor ausente/ilegível nunca vira
            # "aprovado". Vai para a pilha de indecisos, que exige nova
            # triagem, e é listado no relatório para o revisor corrigir.
            if code is None:
                code = UNDECIDED
                if decision_col:
                    warnings.append({
                        "file": path.name,
                        "row": idx + 2,  # +2 = cabeçalho + base 1
                        "issue": f"valor de decisão inválido/vazio ({raw!r}); tratado como 1 (indeciso)",
                    })

            record = dict(row)
            # Colunas derivadas: canonicalizadas para que os três arquivos de
            # saída tenham exatamente o mesmo cabeçalho, independentemente do
            # nome da coluna usado na planilha de origem.
            record.pop(decision_col, None)
            record[DECISION_COL] = str(code)
            record[LABEL_COL] = DECISION_LABELS[code]
            record[SOURCE_COL] = path.name
            record["_order"] = len(records)  # ordenação estável entre arquivos
            records.append(record)

    # As três colunas derivadas vão sempre por último, sem duplicação caso o
    # arquivo de origem já as tenha.
    derived = [DECISION_COL, LABEL_COL, SOURCE_COL]
    columns = [c for c in all_columns if c not in derived] + derived
    return records, columns, warnings


# ---------------------------------------------------------------------------
# Ordenação e escrita
# ---------------------------------------------------------------------------
def sort_records(records: list[dict], mode: str) -> list[dict]:
    """
    Ordena as linhas de saída.

    mode="year": ano de publicação decrescente (mais recentes primeiro, útil
                 para a triagem de full text), com o título normalizado como
                 desempate determinístico.
    mode="none": preserva a ordem de leitura (arquivo de origem e, dentro dele,
                 a ordem original da planilha).
    """
    if mode == "none":
        return sorted(records, key=lambda r: r["_order"])

    def year_of(record: dict) -> int:
        match = re.search(r"\d{4}", record.get("Publication Year") or "")
        # Ano ilegível vai para o fim (0) em vez de ser descartado.
        return int(match.group()) if match else 0

    return sorted(records, key=lambda r: (-year_of(r), clean_title(r.get("Title"))))


def write_outputs(
    records: list[dict], columns: list[str], out_dir: Path, sort_mode: str
) -> dict[str, Path]:
    """
    Escreve um CSV por desfecho e devolve o mapa desfecho -> caminho.

    Usa `utf-8-sig` + CRLF para manter a acentuação correta ao abrir em Excel
    ou Google Sheets (mesma convenção de linha dos CSVs de entrada).
    """
    out_dir.mkdir(parents=True, exist_ok=True)

    grouped: dict[int, list[dict]] = defaultdict(list)
    for record in records:
        grouped[int(record[DECISION_COL])].append(record)

    written: dict[int, Path] = {}
    for code in (ACCEPTED, UNDECIDED, REJECTED):
        rows = sort_records(grouped.get(code, []), sort_mode)
        out_csv = out_dir / OUTPUT_FILES[code]
        with open(out_csv, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(rows)
        written[code] = out_csv

    return written


# ---------------------------------------------------------------------------
# Checagem de integridade
# ---------------------------------------------------------------------------
def reconcile_with_master(records: list[dict], master_csv: Path) -> dict:
    """
    Confere se as linhas agrupadas cobrem exatamente o `annotated_master.csv`.

    Esta é a salvaguarda contra erro silencioso em revisão sistemática: se um
    registro for duplicado entre recortes, ou se algum registro revisado não
    existir no master, o número do PRISMA sai errado. A comparação é feita por
    título normalizado (chave presente em 200/200 registros) com DOI
    normalizado como reinforce para linhas sem título utilizável.

    Sem o master a checagem é pulada (não é erro) e o relatório diz isso.
    """
    if not master_csv.is_file():
        return {"checked": False, "reason": f"master não encontrado: {master_csv}"}

    _, master_rows = read_source_csv(master_csv)
    master_keys = set()
    for row in master_rows:
        key = clean_title(row.get("Title")) or f"doi:{clean_doi(row.get('DOI'))}"
        if key:
            master_keys.add(key)

    output_keys: Counter[str] = Counter()
    for record in records:
        key = clean_title(record.get("Title")) or f"doi:{clean_doi(record.get('DOI'))}"
        if key:
            output_keys[key] += 1

    missing = sorted(master_keys - set(output_keys))          # no master, sem decisão
    unexpected = sorted(set(output_keys) - master_keys)      # revisado, ausente do master
    duplicated = sorted(k for k, n in output_keys.items() if n > 1)

    return {
        "checked": True,
        "master_csv": str(master_csv),
        "master_records": len(master_rows),
        "reviewed_records": len(records),
        "matched": len(master_keys & set(output_keys)),
        "missing_in_review": len(missing),
        "missing_titles": missing[:20],
        "not_in_master": len(unexpected),
        "not_in_master_titles": unexpected[:20],
        "duplicated": len(duplicated),
        "duplicated_titles": duplicated[:20],
        "balanced": (
            len(missing) == 0
            and len(unexpected) == 0
            and len(duplicated) == 0
            and len(records) == len(master_rows)
        ),
    }


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Agrupa as linhas revisadas por desfecho da triagem manual "
            "(0 = rejeitado, 1 = indeciso, 2 = aprovado para full text)."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--input-dir", type=Path, default=DEFAULT_INPUT_DIR,
                        help=f"Diretório com os CSVs revisados (padrão: {DEFAULT_INPUT_DIR})")
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR,
                        help=f"Diretório de saída (padrão: {DEFAULT_OUT_DIR})")
    parser.add_argument("--master", type=Path, default=DEFAULT_MASTER_CSV,
                        help="annotated_master.csv usado na checagem de integridade")
    parser.add_argument("--sort", choices=("year", "none"), default="year",
                        help="Ordenação das linhas: 'year' (ano decrescente) ou 'none'")
    parser.add_argument("--no-check", action="store_true",
                        help="Pula a reconciliação com o annotated_master.csv")
    args = parser.parse_args()

    records, columns, warnings = load_records(args.input_dir)
    written = write_outputs(records, columns, args.out_dir, args.sort)

    counts = Counter(int(r[DECISION_COL]) for r in records)
    total = len(records)

    # Detalhamento por arquivo de origem: mostra de qual recorte do screening
    # vieram os aprovados — é a informação que alimenta o número do PRISMA.
    per_source: dict[str, Counter] = defaultdict(Counter)
    for record in records:
        per_source[record[SOURCE_COL]][int(record[DECISION_COL])] += 1

    reconciliation = (
        {"checked": False, "reason": "desativado por --no-check"}
        if args.no_check
        else reconcile_with_master(records, args.master)
    )

    # ------------------------------------------------------------------ relatório
    report = {
        "timestamp": datetime.now().isoformat(),
        "input_dir": str(args.input_dir),
        "out_dir": str(args.out_dir),
        "total_reviewed": total,
        "decision_scale": {
            "0": "rejeitado (excluído no screening)",
            "1": "indeciso (requer nova triagem)",
            "2": "aprovado (segue para análise de full text)",
        },
        "outputs": {
            str(code): str(written[code]) for code in (ACCEPTED, UNDECIDED, REJECTED)
        },
        "summary": {
            "approved_full_text": {
                "n": counts.get(ACCEPTED, 0),
                "pct": round(100 * counts.get(ACCEPTED, 0) / total, 2) if total else 0.0,
                "file": OUTPUT_FILES[ACCEPTED],
            },
            "undecided": {
                "n": counts.get(UNDECIDED, 0),
                "pct": round(100 * counts.get(UNDECIDED, 0) / total, 2) if total else 0.0,
                "file": OUTPUT_FILES[UNDECIDED],
            },
            "rejected": {
                "n": counts.get(REJECTED, 0),
                "pct": round(100 * counts.get(REJECTED, 0) / total, 2) if total else 0.0,
                "file": OUTPUT_FILES[REJECTED],
            },
        },
        "per_source_file": {
            name: {str(code): n for code, n in sorted(counter.items())}
            for name, counter in sorted(per_source.items())
        },
        "reconciliation": reconciliation,
        "warnings": warnings,
    }
    report_json = args.out_dir / "decision_report.json"
    with open(report_json, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    # ------------------------------------------------------------------ console
    print("=" * 62)
    print("🎯 TRIAGEM CONSOLIDADA (decisão manual)")
    print("=" * 62)
    print(f"  Registros revisados: {total}\n")
    print(f"  2  Aprovado p/ full text  {counts.get(ACCEPTED, 0):>4}"
          f"  ({report['summary']['approved_full_text']['pct']:>5.1f}%)"
          f"  -> {OUTPUT_FILES[ACCEPTED]}")
    print(f"  1  Indeciso              {counts.get(UNDECIDED, 0):>4}"
          f"  ({report['summary']['undecided']['pct']:>5.1f}%)"
          f"  -> {OUTPUT_FILES[UNDECIDED]}")
    print(f"  0  Rejeitado             {counts.get(REJECTED, 0):>4}"
          f"  ({report['summary']['rejected']['pct']:>5.1f}%)"
          f"  -> {OUTPUT_FILES[REJECTED]}")

    print("\n  Por arquivo de origem:")
    for name, counter in sorted(per_source.items()):
        cells = "  ".join(
            f"{code}={counter.get(code, 0):>3}" for code in (REJECTED, UNDECIDED, ACCEPTED)
        )
        print(f"    {name:<44} {cells}")

    print("\n  Integridade vs annotated_master.csv:")
    if not reconciliation.get("checked"):
        print(f"    ⚠️  não verificada ({reconciliation.get('reason')})")
    else:
        mark = "✅" if reconciliation["balanced"] else "❌"
        print(f"    {mark} master={reconciliation['master_records']} · "
              f"revisados={reconciliation['reviewed_records']} · "
              f"casados={reconciliation['matched']}")
        if not reconciliation["balanced"]:
            print(f"       sem decisão: {reconciliation['missing_in_review']} · "
                  f"fora do master: {reconciliation['not_in_master']} · "
                  f"duplicados: {reconciliation['duplicated']}")

    actionable = [w for w in warnings if "inválido" in w.get("issue", "")]
    if actionable:
        print(f"\n  ⚠️  {len(actionable)} linha(s) com decisão ilegível → contadas como indecisas")
    if warnings:
        print(f"  ℹ️  {len(warnings)} aviso(s) no relatório")

    print(f"\n  Saída: {args.out_dir}")
    print(f"  Relatório: {report_json}")


if __name__ == "__main__":
    main()
