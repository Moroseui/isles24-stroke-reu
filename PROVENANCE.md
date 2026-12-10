# Where everything came from

Every file and folder in this repository, with its source and how it was made. When something new is added, it gets a line here before it is committed.

The research system's files come from the [concept-research-scout](https://github.com/Moroseui/concept-research-scout) repository, which is the full working record. "Source commit" below means its main branch at commit `c17281a` (7 Sep 2026, the last change to the system's code).

## Research system (`research-system/`)

| Path here | Source | How it was made |
|---|---|---|
| `code/` | `scout.py`, `setup.py`, `Makefile`, `AGENTS.toml`, `requirements.txt`, `orchestrator/`, `templates/`, `configs/`, `tests/` at the source commit | Copied. Changes: a private config path in the remote-worker module made generic; one unused remote-worker config left out; two prompt examples that quoted details of a chest CT dataset made generic. |
| `charters/CHARTER_baseline.md` | `CHARTER.md` at the source commit | Copied unchanged. The system's first charter: decoding what medical imaging models have found, across public datasets. |
| `charters/CHARTER_isles24.md` | `charters/isles24/CHARTER.md` at the source commit | Copied unchanged. The ISLES'24 charter. |
| `record/ledger_digest_isles24.md` | `evidence/ledger_digest_isles24.md` at the source commit | Copied; one line changed to point to the full history in concept-research-scout. |
| `record/portfolio_brief_isles24.md` | `evidence/portfolio_brief_isles24.md` at the source commit | Copied unchanged. |
| `idea-graveyard.md` | `ledger.jsonl` at the source commit | Generated: one line per numbered idea, latest state of each. Ideas on other public datasets are given by title only, with the chest CT dataset's name left out of one title. |
| `ARCHITECTURE.md`, `SCORING_RUBRIC.md` | `docs/ARCHITECTURE.md`, `docs/SCORING_RUBRIC.md` at the source commit | Copied. |
| `README.md` | Written for this repository | Outline of how the system worked. |

The first charter's full ledger, digest and portfolio brief are not copied here, because they hold specifics from another dataset, a chest CT dataset whose terms don't allow sharing them. They stay in concept-research-scout's history.

## Data (`data/`)

| Path here | Source | How it was made |
|---|---|---|
| ISLES'24 scans and clinical tables | Zenodo record 16813698, version 3 | Not copied. The notebooks download them. |
| `NOTICE.md` | Written for this repository | Credit, citations and licence for ISLES'24. |
| `tables/` | Empty for now | Each table added later gets a line here naming the notebook and shared-module version that produced it, the fold or folds, and which ISLES'24 cases it covers. |

## Report and notebooks (`report/`, `notebooks/`)

| Path here | Source | SHA-256 |
|---|---|---|
| `report/isles24_reu_report.pdf` | The final report PDF of 10 Dec 2026 (working name `report_draft6e_proof_20261210T045145Z.pdf`), copied byte for byte | `7468c277448e1bd9d125350a93243a1c0f41b7d9dfb4d17e1e8f0890d187cede` |
| `notebooks/isles24_repro.py` | Shared module, version r1.47, from the final notebook build, copied byte for byte | `ecbc6b6d33c9882f43ae29ba95c637697f1cfbe6c3818aa782eccb451c742c6a` |
| `notebooks/isles24_repro_1_data_and_tree.ipynb` | Notebook 1, version r1.47, saved without outputs, copied byte for byte | `4ed075d1c6798fad529314476b48808b5375b56746a7596fb3176fce5deef73b` |
| `notebooks/isles24_repro_2_network_vs_tree.ipynb` | Notebook 2, version r1.47, as above | `48f872f0eef3ea50c541e72d9e166bd4dfa5d5f6fcb2b5e9a8d5aa4a102b561f` |
| `notebooks/isles24_repro_3_six_networks.ipynb` | Notebook 3, version r1.47, as above | `9b4fc9b5f0194d1231eb3978a60f8bf34aaf3d894ccd671514640ed6242b5a50` |
| `notebooks/isles24_repro_4_hard_patients.ipynb` | Notebook 4, version r1.47, as above | `02f8eb19bce5a168603f17571ade57e795870d1df2444a69c8c89675f9cb9549` |
| `notebooks/isles24_repro_5_outcome.ipynb` | Notebook 5, version r1.47, as above | `ab2dcb5409b97c48bdea4e72b99dcc38ce320833d29afbe4c55dab9fcca0ca2f` |
| `report/README.md`, `notebooks/README.md` | Written for this repository | From the report and the notebooks' own text. |

This version of the report gives this repository's address in Part 8. The analysis of how the hard-patient findings overlap with recovery outcomes is in `studies/2026-12-04_hard-outcome-overlap/`.

## Studies and indexes (`studies/`, `FIND.md`, `CLAIMS.csv`, `INVENTORY.csv`, `held-privately.md`)

| Path here | Source | How it was made |
|---|---|---|
| `studies/<date>_<name>/notebook/` | The executed Colab notebook in the project's Drive | Snapshot made with `tools/snapshot_notebook.py`: the signed-in account's name and user ID removed from cell metadata, widget state removed. Code, text and printed outputs unchanged. Each folder's MANIFEST.csv gives both SHA-256 values. |
| `studies/<date>_<name>/outputs/` | The run's own output files in the project's Drive folder `isles-pilot` | Copied byte for byte, one file at a time from an allowlist. Some are renamed (for example `_PRIVATE` dropped); MANIFEST.csv gives each original name and location. |
| `studies/<date>_<name>/README.md`, `MANIFEST.csv` | Written for this repository | From the notebook, its printed output and its output files. |
| `FIND.md`, `CLAIMS.csv`, `INVENTORY.csv`, `held-privately.md` | Written for this repository | Indexes over the study folders and the project's records. |
| `docs/METHODS.md` | Written for this repository | From the study folders and the project's working report draft; it states no results. |
| `tools/` | Written for this repository | The snapshot script, the check run on every commit before it is pushed, and the script that builds the public copy. |
| `docs/PUBLIC_COPY.md` | Written for this repository | What the public copy changed from the private record and why. |
| `PUBLIC_CHANGES.csv` (public copy only) | Written by `tools/build_public_candidate.py` | One row per file that differs from the private record, with both SHA-256 values. |

## Front matter

| Path here | Source |
|---|---|
| `README.md` | Written for this repository; credits copied from the public notebooks' credit block. |
| `LICENSE`, `LICENSE-data-and-report` | Written for this repository (MIT for code; CC BY-NC-SA 4.0 for ISLES'24-adapted material, the report and the written pages). |
