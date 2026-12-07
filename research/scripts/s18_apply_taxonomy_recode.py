#!/usr/bin/env python3
# research/scripts/s18_apply_taxonomy_recode.py
"""Aplica a decisao de taxonomia RQ2 aos CSVs de triagem por cluster (etapa 18).

Entrada: research/results/fulltext-triage/c01..c08_triage_extraction.csv
Saidas: os proprios CSVs por cluster e 17_taxonomy_recode_audit.csv.
17_unified_triage_extraction.csv NAO e editado (artefato derivado).

Uso:
  python research/scripts/s18_apply_taxonomy_recode.py --check-only
  python research/scripts/s18_apply_taxonomy_recode.py
"""
from __future__ import annotations

import argparse
import collections
import csv
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT_DIR = REPO_ROOT / "research/results/fulltext-triage"
DEFAULT_AUDIT = DEFAULT_INPUT_DIR / "17_taxonomy_recode_audit.csv"
CLUSTER_FILES = tuple(f"c{i:02d}_triage_extraction.csv" for i in range(1, 9))
AUDIT_FIELDS = ["Paper_ID", "coluna", "antes", "depois", "gap_origem"]
TAX_COLUMNS = (
    "Tax_Task", "Tax_Role", "Tax_Grounding", "Tax_Deployment",
    "Tax_Evaluation", "Tax_Architecture", "Tax_Artifact",
)
NEW_VALUES = {
    "Tax_Task": ['Declarative Specification Translation', 'Fairness/Bias Assessment'],
    "Tax_Role": ['Predictor/Forecaster', 'Formalizer/Planner'],
    "Tax_Grounding": ['Ontology/Schema-grounded', 'Rule/SOP-grounded'],
    "Tax_Deployment": ['Privacy/Data-sovereign', 'Cost/Latency-constrained'],
    "Tax_Evaluation": ['Uncertainty/Confidence', 'Secondary Study/Position Paper'],
    "Tax_Architecture": ['NL→Declarative Specification', 'Symbolic/Compound Orchestration'],
    "Tax_Artifact": ['Multimodal Artifacts', 'Normative Rules/Declarative Constraints'],
}

# 84 Paper_IDs da auditoria original + C02_11 (reavaliado apos troca de PDF).
# Lista vazia = nenhum dos 14 valores se aplica; gap permanece como pendencia.
EXCLUDED_AFTER_AUDIT = ("C01_15", "C02_04")
REEVALUATED = {
    "C02_11": (
        "PDF substituido pelo paper correto de Su et al. (Computers 2025, 14, 481); "
        "gap sobre feedback-to-index priors / task-level trust regions nao corresponde a nenhum "
        "dos 14 valores adotados (permanece TAXONOMY GAP)."
    ),
}

RECODE_MAP: dict[str, list[tuple[str, str, str]]] = {
    "C01_01": [],  # gap nao adotado; permanece pendente
    "C01_02": [
        ('Tax_Evaluation', 'Uncertainty/Confidence', 'semantic entropy / uncertainty quantification as evaluation dimension (Tax_Evaluation); chain-of-thought query disambiguation and ambiguity resolution as task/role (Tax_Task/Tax_Role)'),
    ],
    "C01_03": [
        ('Tax_Grounding', 'Ontology/Schema-grounded', 'QDMR-like abstract logical representation translated to PM tool API calls is not captured by NL->SQL/NL->Code (Tax_Architecture); PM question taxonomy as prompt structure is a distinct grounding mechanism (Tax_Grounding)'),
        ('Tax_Architecture', 'NL→Declarative Specification', 'QDMR-like abstract logical representation translated to PM tool API calls is not captured by NL->SQL/NL->Code (Tax_Architecture); PM question taxonomy as prompt structure is a distinct grounding mechanism (Tax_Grounding)'),
    ],
    "C01_04": [
        ('Tax_Task', 'Declarative Specification Translation', 'declarative specification translation/comprehension in Tax_Task.'),
    ],
    "C01_05": [
        ('Tax_Role', 'Formalizer/Planner', 'natural-language-to-declarative-rule/constraint generation role (Tax_Role); syntax- and label-validation of generated constraints as grounding (Tax_Grounding)'),
        ('Tax_Grounding', 'Rule/SOP-grounded', 'natural-language-to-declarative-rule/constraint generation role (Tax_Role); syntax- and label-validation of generated constraints as grounding (Tax_Grounding)'),
        ('Tax_Architecture', 'NL→Declarative Specification', 'natural-language-to-declarative-rule/constraint generation role (Tax_Role); syntax- and label-validation of generated constraints as grounding (Tax_Grounding)'),
    ],
    "C01_06": [],  # gap nao adotado; permanece pendente
    "C01_07": [],  # gap nao adotado; permanece pendente
    "C01_08": [],  # gap nao adotado; permanece pendente
    "C01_09": [],  # gap nao adotado; permanece pendente
    "C01_10": [
        ('Tax_Task', 'Fairness/Bias Assessment', 'fairness/discrimination assessment in Tax_Task.'),
    ],
    "C01_11": [
        ('Tax_Grounding', 'Ontology/Schema-grounded', 'grounding via task-specific semantic Knowledge Model plus tool/scope configuration (Tax_Grounding/Tax_Architecture)'),
    ],
    "C01_12": [],  # gap nao adotado; permanece pendente
    "C01_13": [
        ('Tax_Deployment', 'Privacy/Data-sovereign', 'privacy-preserving/private LLM consideration is only partly covered by Local/Private in Tax_Deployment.'),
    ],
    "C01_14": [
        ('Tax_Evaluation', 'Secondary Study/Position Paper', 'proactive/conversationally actionable ABPMS with LLM-initiated dialogue (Tax_Role/Tax_Architecture); literature survey as evidence type (Tax_Evaluation)'),
    ],
    "C01_15": [],  # EXCLUDE apos auditoria; pulado em tempo de execucao
    "C01_16": [],  # gap nao adotado; permanece pendente
    "C01_17": [],  # gap nao adotado; permanece pendente
    "C01_18": [],  # gap nao adotado; permanece pendente
    "C01_19": [],  # gap nao adotado; permanece pendente
    "C01_20": [],  # gap nao adotado; permanece pendente
    "C01_21": [],  # gap nao adotado; permanece pendente
    "C01_22": [
        ('Tax_Architecture', 'Symbolic/Compound Orchestration', 'prompt-emulated multi-role orchestration is only partly covered by Multi-agent.'),
    ],
    "C01_23": [
        ('Tax_Evaluation', 'Secondary Study/Position Paper', 'multimodal foundation-model architecture (MoME / mixture-of-modality experts) (Tax_Architecture); constrained decoding and guardrails as grounding (Tax_Grounding); position/vision paper as evidence type (Tax_Evaluation)'),
    ],
    "C02_02": [
        ('Tax_Role', 'Predictor/Forecaster', 'Predictor/Forecaster role (FM used as online next-activity predictor; Interpreter is the nearest controlled role).'),
    ],
    "C02_03": [
        ('Tax_Role', 'Predictor/Forecaster', 'retriever/predictor role and data-attribute-aware retrieval grounding are not cleanly represented by the controlled roles and grounding values.'),
        ('Tax_Grounding', 'Ontology/Schema-grounded', 'retriever/predictor role and data-attribute-aware retrieval grounding are not cleanly represented by the controlled roles and grounding values.'),
    ],
    "C02_04": [],  # EXCLUDE apos auditoria; pulado em tempo de execucao
    "C02_05": [],  # gap nao adotado; permanece pendente
    "C02_06": [],  # gap nao adotado; permanece pendente
    "C02_07": [
        ('Tax_Artifact', 'Multimodal Artifacts', 'multimodal IoT event-log generation and spatio-temporal validation are not cleanly represented by current PM task/architecture/artifact labels; RAG+LoRA+tool-like multimodal components exceed simple architecture labels. Full-text review 2026-11-22 correction: title/authors replaced with full-text values (El Kodssi; Sbai; Ait Manssour; DOI 10.1007/s44443-026-00700-y); the previous paraphrased title and authors were incorrect.'),
    ],
    "C02_08": [],  # gap nao adotado; permanece pendente
    "C02_09": [],  # gap nao adotado; permanece pendente
    "C02_10": [
        ('Tax_Grounding', 'Ontology/Schema-grounded', 'IoT process discovery with physics-informed validation and ontology-grounded enrichment spans log extraction, discovery, and conformance-like validation beyond current labels.'),
    ],
    "C02_11": [],  # reavaliado; nenhum valor adotado
    "C02_12": [
        ('Tax_Role', 'Predictor/Forecaster', 'process-specific tokenization/replaced embeddings and the predictor/forecaster role are not cleanly captured by the controlled vocabulary.'),
    ],
    "C02_13": [],  # gap nao adotado; permanece pendente
    "C02_15": [
        ('Tax_Artifact', 'Multimodal Artifacts', 'multi-source IoT log integration, lifecycle/self-loop handling, and sensor-state abstraction are not fully represented by current Artifact and Evaluation values.'),
    ],
    "C02_16": [],  # gap nao adotado; permanece pendente
    "C02_17": [
        ('Tax_Role', 'Predictor/Forecaster', 'Predictor/Forecaster role;'),
    ],
    "C02_18": [],  # gap nao adotado; permanece pendente
    "C02_19": [],  # gap nao adotado; permanece pendente
    "C02_20": [],  # gap nao adotado; permanece pendente
    "C02_21": [],  # gap nao adotado; permanece pendente
    "C03_01": [
        ('Tax_Artifact', 'Multimodal Artifacts', 'multimodal/visual grounding of a process-model image is not distinct from Artifact-grounded.'),
    ],
    "C03_02": [
        ('Tax_Deployment', 'Cost/Latency-constrained', 'latency-accuracy-cost trilemma absent from Tax_Deployment/Tax_Evaluation.'),
        ('Tax_Evaluation', 'Secondary Study/Position Paper', 'technology-readiness (TRL) assessment and bibliometric SLR as study/evaluation type not in Tax_Evaluation;'),
        ('Tax_Artifact', 'Multimodal Artifacts', 'IoT sensor-stream tri-convergence and sensor-to-event transformation not covered by Tax_Artifact/Tax_Architecture;'),
    ],
    "C03_03": [
        ('Tax_Architecture', 'Symbolic/Compound Orchestration', 'multi-model consensus/ensemble orchestration is only partially covered by Multi-agent.'),
    ],
    "C03_04": [],  # gap nao adotado; permanece pendente
    "C03_05": [
        ('Tax_Evaluation', 'Secondary Study/Position Paper', 'secondary-study/landscape evaluation and peripheral LLM treatment are not represented in Tax_Evaluation/Tax_Role.'),
    ],
    "C03_06": [],  # gap nao adotado; permanece pendente
    "C03_07": [
        ('Tax_Grounding', 'Rule/SOP-grounded', 'regulatory constraint characterization/operationalization for prescriptive models is not distinct from Conformance; regulatory texts are not an explicit Tax_Artifact.'),
        ('Tax_Artifact', 'Normative Rules/Declarative Constraints', 'regulatory constraint characterization/operationalization for prescriptive models is not distinct from Conformance; regulatory texts are not an explicit Tax_Artifact.'),
    ],
    "C03_08": [
        ('Tax_Evaluation', 'Secondary Study/Position Paper', 'SLR + demonstration-tool format has no matching Tax_Evaluation value.'),
    ],
    "C03_09": [],  # gap nao adotado; permanece pendente
    "C03_10": [
        ('Tax_Evaluation', 'Uncertainty/Confidence', 'capability-based LLM selection (context window, visual prompting, text-to-SQL, factuality) and output self-evaluation (confidence/ensembling/self-reflection) are only partly covered by Tax_Evaluation;'),
    ],
    "C03_11": [],  # gap nao adotado; permanece pendente
    "C03_12": [
        ('Tax_Evaluation', 'Secondary Study/Position Paper', 'dissertation/extended-abstract format has no matching Tax_Evaluation value.'),
    ],
    "C03_13": [
        ('Tax_Artifact', 'Multimodal Artifacts', 'library/API-level PM-on-LLM module and multimodal visual abstraction are only partially covered by Tool-augmented/Artifact-grounded.'),
    ],
    "C03_14": [
        ('Tax_Grounding', 'Rule/SOP-grounded', "'Process Norm' (weighted declarative constraints defining desired behavior for deviation scoring) is not represented in Tax_Artifact;"),
        ('Tax_Artifact', 'Normative Rules/Declarative Constraints', "'Process Norm' (weighted declarative constraints defining desired behavior for deviation scoring) is not represented in Tax_Artifact;"),
    ],
    "C04_01": [],  # gap nao adotado; permanece pendente
    "C04_02": [],  # gap nao adotado; permanece pendente
    "C04_03": [],  # gap nao adotado; permanece pendente
    "C04_04": [],  # gap nao adotado; permanece pendente
    "C04_05": [
        ('Tax_Task', 'Declarative Specification Translation', 'translating NL sentences into machine-checkable Declare/LTL constraints is only partially covered by Annotator/Code Generator; natural-language process descriptions as input artifact not covered by Tax_Artifact.'),
        ('Tax_Role', 'Formalizer/Planner', 'translating NL sentences into machine-checkable Declare/LTL constraints is only partially covered by Annotator/Code Generator; natural-language process descriptions as input artifact not covered by Tax_Artifact.'),
        ('Tax_Architecture', 'NL→Declarative Specification', 'translating NL sentences into machine-checkable Declare/LTL constraints is only partially covered by Annotator/Code Generator; natural-language process descriptions as input artifact not covered by Tax_Artifact.'),
        ('Tax_Artifact', 'Normative Rules/Declarative Constraints', 'translating NL sentences into machine-checkable Declare/LTL constraints is only partially covered by Annotator/Code Generator; natural-language process descriptions as input artifact not covered by Tax_Artifact.'),
    ],
    "C04_06": [
        ('Tax_Role', 'Formalizer/Planner', "'LLM-as-formalizer' role (NL->PDDL goal encoding; closest Query Generator/Code Generator); solver/planner-grounded reliability (closest Code-verified/Auditable); planner-orchestrated neuro-symbolic architecture (closest Tool-augmented/NL-to-Code)."),
        ('Tax_Architecture', 'NL→Declarative Specification', "'LLM-as-formalizer' role (NL->PDDL goal encoding; closest Query Generator/Code Generator); solver/planner-grounded reliability (closest Code-verified/Auditable); planner-orchestrated neuro-symbolic architecture (closest Tool-augmented/NL-to-Code)."),
        ('Tax_Architecture', 'Symbolic/Compound Orchestration', "'LLM-as-formalizer' role (NL->PDDL goal encoding; closest Query Generator/Code Generator); solver/planner-grounded reliability (closest Code-verified/Auditable); planner-orchestrated neuro-symbolic architecture (closest Tool-augmented/NL-to-Code)."),
    ],
    "C04_07": [],  # gap nao adotado; permanece pendente
    "C04_08": [
        ('Tax_Role', 'Formalizer/Planner', "'process-model/formal-specification generator' role (closest Code Generator/Hypothesis Generator); 'knowledge-driven hallucination / evidence adherence' reliability dimension (closest Ungrounded/Artifact-grounded)."),
        ('Tax_Architecture', 'NL→Declarative Specification', "'process-model/formal-specification generator' role (closest Code Generator/Hypothesis Generator); 'knowledge-driven hallucination / evidence adherence' reliability dimension (closest Ungrounded/Artifact-grounded)."),
    ],
    "C04_09": [
        ('Tax_Architecture', 'Symbolic/Compound Orchestration', "'formal-model-guided (Petri-net-of-thoughts) prompting with the LLM reasoning process itself as an event log' is only partially covered by Prompt-only/Abstraction-based."),
    ],
    "C04_10": [],  # gap nao adotado; permanece pendente
    "C04_11": [
        ('Tax_Architecture', 'Symbolic/Compound Orchestration', "task types inside agentic workflows (prompt optimizers, routers, ensembles, evaluators, output improvers) and 'AI-Based Agents Workflow (AgWf)' are not in Tax_Role/Tax_Architecture; mapped to Agent/Multi-agent/Tool-augmented."),
    ],
    "C04_12": [
        ('Tax_Role', 'Formalizer/Planner', "'formal specification/formula generator' role (LTL/DL; closest Code Generator/Hypothesis Generator); solver/model-checker-verified grounding (closest Code-verified/Auditable); 'temporal-logic declarative specifications' as artifact (closest Process Models)."),
        ('Tax_Architecture', 'NL→Declarative Specification', "'formal specification/formula generator' role (LTL/DL; closest Code Generator/Hypothesis Generator); solver/model-checker-verified grounding (closest Code-verified/Auditable); 'temporal-logic declarative specifications' as artifact (closest Process Models)."),
        ('Tax_Artifact', 'Normative Rules/Declarative Constraints', "'formal specification/formula generator' role (LTL/DL; closest Code Generator/Hypothesis Generator); solver/model-checker-verified grounding (closest Code-verified/Auditable); 'temporal-logic declarative specifications' as artifact (closest Process Models)."),
    ],
    "C04_13": [
        ('Tax_Architecture', 'Symbolic/Compound Orchestration', "'causal process discovery view / multi-layered knowledge graph narrative' not covered by Tax_Artifact/Tax_Architecture; mapped to Process Models/DFGs and Abstraction-based."),
    ],
    "C06_03": [],  # gap nao adotado; permanece pendente
    "C06_04": [
        ('Tax_Grounding', 'Rule/SOP-grounded', 'SOP/rule-based domain-knowledge grounding (normative rules as grounding source not covered by Tax_Grounding).'),
        ('Tax_Artifact', 'Normative Rules/Declarative Constraints', 'SOP/rule-based domain-knowledge grounding (normative rules as grounding source not covered by Tax_Grounding).'),
    ],
    "C06_05": [
        ('Tax_Deployment', 'Privacy/Data-sovereign', "'graceful degradation from AI to rule-based processing plus manual confirmation' (mais proximo: Architecture Tool-augmented/Human-in-the-loop; Grounding Code-verified) e 'data sovereignty / air-gapped on-premise processing' (mais proximo: Deployment Local/Private, Auditable/Compliant)."),
    ],
    "C06_07": [
        ('Tax_Deployment', 'Cost/Latency-constrained', "'energy/sustainability cost of LLM use' como desafio aberto sem slot na taxonomia (campo livre de desafios); sem gap estrutural adicional."),
    ],
    "C06_08": [],  # gap nao adotado; permanece pendente
    "C06_09": [
        ('Tax_Grounding', 'Rule/SOP-grounded', "'semantic anomaly detection (distincao raridade vs. indesejabilidade)' e 'constraint-level explainability / restricoes DECLARE como artefato' - valores mais proximos: Anomaly Detection e Process Models/Auditable."),
        ('Tax_Artifact', 'Normative Rules/Declarative Constraints', "'semantic anomaly detection (distincao raridade vs. indesejabilidade)' e 'constraint-level explainability / restricoes DECLARE como artefato' - valores mais proximos: Anomaly Detection e Process Models/Auditable."),
    ],
    "C07_01": [
        ('Tax_Grounding', 'Ontology/Schema-grounded', 'ontology/terminology grounding (SNOMED-CT plus lexical-variant dictionary) is not covered by the Grounding values.'),
    ],
    "C07_02": [
        ('Tax_Grounding', 'Ontology/Schema-grounded', 'terminology grounding through a learned activity synonym reference list.'),
        ('Tax_Architecture', 'Symbolic/Compound Orchestration', 'multi-LLM orchestration/compound AI pipelines (chain of specialized LLMs plus a symbolic module) is not captured by Multi-agent or Tool-augmented.'),
    ],
    "C07_03": [
        ('Tax_Artifact', 'Multimodal Artifacts', 'multimodal event-log artifacts (X-ray images, planned audio/video) are not covered by the Artifact values.'),
    ],
    "C07_04": [
        ('Tax_Grounding', 'Rule/SOP-grounded', 'text-extracted IF-THEN normative rules as an artifact between Metadata and Process Models.'),
        ('Tax_Artifact', 'Normative Rules/Declarative Constraints', 'text-extracted IF-THEN normative rules as an artifact between Metadata and Process Models.'),
    ],
    "C07_05": [
        ('Tax_Grounding', 'Rule/SOP-grounded', 'text-extracted IF-THEN normative rules as an artifact between Metadata and Process Models.'),
        ('Tax_Artifact', 'Normative Rules/Declarative Constraints', 'text-extracted IF-THEN normative rules as an artifact between Metadata and Process Models.'),
    ],
    "C07_06": [
        ('Tax_Architecture', 'Symbolic/Compound Orchestration', 'hybrid symbolic-LLM conformance architecture with RAG-backed process models is not captured by existing Architecture labels.'),
        ('Tax_Artifact', 'Multimodal Artifacts', 'multimodal sensor artifacts (gaze, instrument and vitals streams) and MR spatial overlays are not covered by the Artifact values.'),
    ],
    "C08_01": [],  # gap nao adotado; permanece pendente
    "C08_02": [
        ('Tax_Evaluation', 'Uncertainty/Confidence', "Causal Explainability Score and confidence-vs-expert correlation have no Evaluation value; 'Expert Review; Text Quality; PM Metrics' used as closest."),
    ],
    "C08_03": [
        ('Tax_Architecture', 'Symbolic/Compound Orchestration', "self-evolving externalized decision policies and 'execution form' (compiled Python vs LLM prompt) are not represented in Role/Architecture values; 'Agent; Code Generator; NL->Code; Self-correcting' used as closest."),
    ],
    "C08_04": [],  # gap nao adotado; permanece pendente
}


def normalize_cell(value: str) -> str:
    parts = (p.strip() for p in (value or "").split(";"))
    return "; ".join(dict.fromkeys(p for p in parts if p))


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8-sig", errors="replace") as fh:
        reader = csv.DictReader(fh)
        return list(reader.fieldnames or []), list(reader)


def write_cluster_csv(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    raw = path.read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    quoting = csv.QUOTE_ALL if raw.lstrip(b"\xef\xbb\xbf").startswith(b"\"Paper_ID\"") else csv.QUOTE_MINIMAL
    terminator = "\n" if quoting == csv.QUOTE_ALL else "\r\n"
    import io
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, fieldnames=fieldnames, lineterminator=terminator, quoting=quoting)
    writer.writeheader()
    writer.writerows(rows)
    payload = buf.getvalue().encode("utf-8")
    path.write_bytes((b"\xef\xbb\xbf" if bom else b"") + payload)


def plan(input_dir: Path) -> tuple[list[dict[str, str]], list[str], dict[str, int]]:
    audit: list[dict[str, str]] = []
    warnings: list[str] = []
    stats = collections.Counter()
    for filename in CLUSTER_FILES:
        path = input_dir / filename
        fieldnames, rows = read_csv(path)
        stats["files"] += 1
        for row in rows:
            pid = row.get("Paper_ID", "")
            if pid not in RECODE_MAP:
                continue
            stats["mapped_rows"] += 1
            if row.get("Include_Exclude") != "INCLUDE":
                stats["skipped_exclude"] += 1
                continue
            notes = row.get("Notes") or ""
            for column, value, gap in RECODE_MAP[pid]:
                if column not in TAX_COLUMNS or value not in NEW_VALUES[column]:
                    warnings.append(f"{pid}: valor/coluna fora do vocabulario: {column}={value}")
                    continue
                if gap not in notes:
                    warnings.append(f"{pid}: gap_origem ausente em Notes: {gap[:70]}")
                    continue
                before = row.get(column) or ""
                normalized = normalize_cell(before)
                if value in [p.strip() for p in normalized.split(";") if p.strip()]:
                    stats["already_present"] += 1
                    continue
                after = normalized + ("; " if normalized else "") + value
                row[column] = after
                audit.append({
                    "Paper_ID": pid, "coluna": column, "antes": before,
                    "depois": after, "gap_origem": gap,
                })
                stats["changes"] += 1
    stats["papers_changed"] = len({a["Paper_ID"] for a in audit})
    return audit, warnings, dict(stats)


def write_audit(path: Path, audit: list[dict[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=AUDIT_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(audit)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, default=DEFAULT_INPUT_DIR)
    parser.add_argument("--audit", type=Path, default=DEFAULT_AUDIT)
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()

    audit, warnings, stats = plan(args.input_dir)
    print(f"mapa explicito: {len(RECODE_MAP)} Paper_IDs")
    print(f"arquivos: {stats.get('files', 0)}; linhas mapeadas: {stats.get('mapped_rows', 0)}; EXCLUDE pulados: {stats.get('skipped_exclude', 0)}")
    print(f"recodificacoes planejadas: {stats.get('changes', 0)} em {stats.get('papers_changed', 0)} papers; ja presentes: {stats.get('already_present', 0)}")
    for w in warnings:
        print("AVISO: " + w, file=sys.stderr)
    if warnings:
        return 2
    if args.check_only:
        for row in audit[:5]:
            value = row['depois'].split(';')[-1].strip()
            print(f"  {row['Paper_ID']} {row['coluna']}: +{value}")
        if len(audit) > 5:
            print(f"  ... ({len(audit) - 5} outras)")
        return 0

    if audit:
        for filename in CLUSTER_FILES:
            path = args.input_dir / filename
            fieldnames, rows = read_csv(path)
            changed = False
            for row in rows:
                pid = row.get("Paper_ID", "")
                for column, value, gap in RECODE_MAP.get(pid, []):
                    if any(a["Paper_ID"] == pid and a["coluna"] == column and a["depois"].endswith(value) for a in audit):
                        normalized = normalize_cell(row.get(column) or "")
                        if value not in [p.strip() for p in normalized.split(";") if p.strip()]:
                            row[column] = normalized + ("; " if normalized else "") + value
                            changed = True
            if changed:
                write_cluster_csv(path, fieldnames, rows)
        write_audit(args.audit, audit)
    print(f"auditoria escrita: {args.audit} ({len(audit)} linhas)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
