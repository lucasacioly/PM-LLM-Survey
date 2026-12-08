# LLMs in Process Mining — Systematic Review

Replication package for the systematic literature review **"Large Language Models in
Process Mining: A Systematic Review, Taxonomy and Research Agenda"**.

The study follows Kitchenham and Charters for the review protocol and reports the
search and selection process according to PRISMA 2020. Six databases were searched on
6 September 2026, covering 2022–2026. From 353 identified records, 97 studies were
included after deduplication, title/abstract screening, and full-text assessment.

## Repository structure

```
research/
  scripts/        Reproducible pipeline (stages s01–s22)
  results/        Derived artifacts: screening, clustering, PRISMA, synthesis, narrative
  docs/           Protocol, search strategy, screening and taxonomy notes
  sources/        Bibliographic exports and PDF metadata per database
  articles/       PDF inventory (raw PDFs are not redistributed)
survey/           Elsevier CAS manuscript (git submodule)
core/             Templates and review frameworks
```

## Data availability

All derived artifacts needed to audit and reproduce the review are versioned:

- search strategy and raw bibliographic exports (`research/sources/`);
- screening, clustering and full-text triage tables (`research/results/`);
- PRISMA flow data and figure (`research/results/19_prisma/`);
- RQ synthesis tables and evidence (`research/results/20_synthesis/`);
- manuscript bibliography and narrative (`research/results/21_narrative/`);
- scripts for every stage (`research/scripts/`).

For copyright reasons the repository does **not** redistribute publisher PDFs, the
extracted full texts, or figures cropped from them. These are excluded via
`.gitignore`; their identifiers (DOI and metadata) are preserved in
`research/articles/pdf_inventory.csv` and in the per-database exports.

## Reproducibility

Requirements: Python 3.13 (see `.tool-versions`). Install dependencies with:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

The pipeline is organized as numbered stages under `research/scripts/`
(`s01_…` through `s22_…`). Later stages consume the CSV/JSON artifacts produced by
earlier stages under `research/results/`. PDF acquisition (`s04`) and embedding-based
steps require network access and the corresponding source exports under
`research/sources/`.

A quick validation of the consolidated triage file and the taxonomy vocabulary can be
run with:

```bash
python research/scripts/s17_unify_full_text_triage_csvs.py --check-only
```

## Manuscript

The manuscript is built from `survey/` with the Elsevier CAS class:

```bash
cd survey && make
```

The `.tex` files in `survey/` are the only source of the manuscript text. They are
edited by hand; no script generates or overwrites them.

## Citation

If you use this repository, please cite it using the metadata in
[`CITATION.cff`](CITATION.cff). A BibTeX entry is:

```bibtex
@misc{acioly2026llmspm,
  title        = {Large Language Models in Process Mining: A Systematic Review, Taxonomy and Research Agenda},
  author       = {Acioly, Lucas},
  year         = {2026},
  howpublished = {\url{https://github.com/lucasacioly/PM-LLM-Survey}},
  note         = {Replication package}
}
```

Once a release is archived (e.g., via Zenodo), replace the repository URL with the
DOI in `CITATION.cff` and in the manuscript's data availability statement.

## License

- Source code: [MIT](LICENSE).
- Data and research artifacts: [CC-BY-4.0](LICENSE-data).

## Contact

Lucas Acioly — lucasacioly@outlook.com
