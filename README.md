# ISLES'24 stroke lesion research (REU 2026)

Exploratory research on the ISLES'24 stroke dataset: predicting the final infarct from admission imaging, finding which patients are hard, and predicting recovery. Carried out in a 2026 REU at the University at Buffalo under Prof. Mingchen Gao. The work also used an LLM-based research system to propose, vet and organise ideas.

## Start here

- **Report:** [`report/`](report/): the final report (PDF, 47 pages)
- **Notebooks:** [`notebooks/`](notebooks/): five Colab notebooks that rerun selected comparisons from the public data
- **How the work was done:** [`docs/METHODS.md`](docs/METHODS.md): the data, patient groups, models and scoring, and how each kind of idea was tested, with links to the runs
- **Every study and result:** [`FIND.md`](FIND.md) leads to the 68 study folders under [`studies/`](studies/), grouped by research question and by date, with the notebook as it ran, its outputs and where each file came from. Those study notebooks are records of past runs, not meant to be run again: they point to the project's private Drive folders. To rerun the work, use the five notebooks in `notebooks/`. [`CLAIMS.csv`](CLAIMS.csv) maps each number to its file; [`INVENTORY.csv`](INVENTORY.csv) lists the sources.
- **Trained models:** [moroseui/isles24-stroke-reu on Hugging Face](https://huggingface.co/moroseui/isles24-stroke-reu): the six final nnU-Net networks (as safetensors) and the XGBoost tree, with the saved predictions, scored masks and feature files for the 49 held-out patients. Release commit `bdfb0d3972fb155400695c610b1c4a2e16efd7ea` (its model, code and prediction files are byte-identical to the first release commit `42c47748003329d7eb66aa1a57fd123fdce362b9`; only the model card and its checksum line were updated). Research use only, not for clinical use.
- **Research system:** [`research-system/`](research-system/): how the LLM research system worked, its code, and the [idea graveyard](research-system/idea-graveyard.md)
- **Full working record:** [concept-research-scout](https://github.com/Moroseui/concept-research-scout), the system's original repository with its complete history

## Names of the patient groups

The 99 development patients built the methods. Of the 49 held-out patients, 25 form the **interim test set**, scored once partway through, and 24 form the **final test set**, sealed until the end. The notebooks and run records use older names for these groups in their saved outputs: the *first check* is the interim test set, and the *second check* (also *reserve check*) is the final test set. The study pages use the new names.

## Data

This repository does not copy the ISLES'24 scans. The notebooks download them from Zenodo (record 16813698, version 3, https://doi.org/10.5281/zenodo.16813698). Material here adapted from ISLES'24 is under CC BY-NC-SA 4.0; see [`data/NOTICE.md`](data/NOTICE.md) for credit and citations.

## Still to be added

On 10 Dec 2026 about 3,300 more files from the project's Drive were added to the study folders, each under `drive-record/`: earlier, failed and smoke runs, run logs and records, per-fold tables, Colab notebook copies, and pictures of scan slices. [docs/DRIVE_RECORDS.md](docs/DRIVE_RECORDS.md) explains what they are and how they were checked. Still to come:

- **A second, smaller batch from Drive:** about 110 files of earlier runs (mostly September) and Colab notebooks, and a few large PDFs of scan pictures.

Left out on purpose: the ISLES'24 scan volumes, label masks and whole clinical tables (download them from the dataset; pictures of single slices and a few clinical values in per-case tables are here, as [`data/NOTICE.md`](data/NOTICE.md) explains), a third-party brain atlas under its own licence (linked instead), and exact copies of files already here. [`INVENTORY.csv`](INVENTORY.csv) gives the status of every source.

## Where things came from

[`PROVENANCE.md`](PROVENANCE.md) lists every file and folder with its source and how it was made. [`docs/PUBLIC_COPY.md`](docs/PUBLIC_COPY.md) says what this public copy changed from the private record and why; [`PUBLIC_CHANGES.csv`](PUBLIC_CHANGES.csv) lists each changed file.

## Licences

- Code (the .py files, `tools/`, `research-system/code/` and the code cells of the notebooks): MIT ([`LICENSE`](LICENSE))
- Anything computed from ISLES'24 (run outputs, tables, notebook outputs, figures drawn from the data): CC BY-NC-SA 4.0, as the dataset requires ([`LICENSE-data-and-report`](LICENSE-data-and-report))
- Report, the project's own figures and the other written pages: CC BY-NC-SA 4.0 by the author's choice
- The `drive-record/` folders in `studies/` follow the same split: archived code is MIT, and outputs, tables and pictures computed from ISLES'24 are CC BY-NC-SA 4.0. Anything there from another source, such as package metadata that pip recorded, keeps its own terms.

## Credits

Partho Bhattacharya (University at Buffalo), undergraduate research project (REU) supervised by Prof. Mingchen Gao. The notebooks, their shared module and the report were generated with Claude (Anthropic) and ChatGPT (OpenAI) through the same review process: Claude drafted and tested each version, ChatGPT reviewed it, and Partho Bhattacharya decided the open questions.
