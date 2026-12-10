# ISLES'24 stroke lesion research (REU 2026)

Exploratory research on the ISLES'24 stroke dataset: predicting the final infarct from admission imaging, finding which patients are hard, and predicting recovery. Carried out in a 2026 REU at the University at Buffalo under Prof. Mingchen Gao. The work also used an LLM-based research system to propose, vet and organise ideas.

## Start here

- **Report:** [`report/`](report/): the final report (PDF, 47 pages)
- **Notebooks:** [`notebooks/`](notebooks/): five Colab notebooks that rerun selected comparisons from the public data
- **How the work was done:** [`docs/METHODS.md`](docs/METHODS.md): the data, patient groups, models and scoring, and how each kind of idea was tested, with links to the runs
- **Every study and result:** [`FIND.md`](FIND.md) leads to the 67 study folders under [`studies/`](studies/), grouped by research question and by date, with the notebook as it ran, its outputs and where each file came from. Those study notebooks are records of past runs, not meant to be run again: they point to the project's private Drive folders. To rerun the work, use the five notebooks in `notebooks/`. [`CLAIMS.csv`](CLAIMS.csv) maps each number to its file; [`INVENTORY.csv`](INVENTORY.csv) lists the sources.
- **Research system:** [`research-system/`](research-system/): how the LLM research system worked, its code, and the [idea graveyard](research-system/idea-graveyard.md)
- **Full working record:** [concept-research-scout](https://github.com/Moroseui/concept-research-scout), the system's original repository with its complete history

## Names of the patient groups

The 99 development patients built the methods. Of the 49 held-out patients, 25 form the **interim test set**, scored once partway through, and 24 form the **final test set**, sealed until the end. The notebooks and run records use older names for these groups in their saved outputs: the *first check* is the interim test set, and the *second check* (also *reserve check*) is the final test set. The study pages use the new names.

## Data

This repository does not copy the ISLES'24 scans. The notebooks download them from Zenodo (record 16813698, version 3, https://doi.org/10.5281/zenodo.16813698). Material here adapted from ISLES'24 is under CC BY-NC-SA 4.0; see [`data/NOTICE.md`](data/NOTICE.md) for credit and citations.

## Still to be added

This repository is being completed in stages. Still to come:

- **Earlier, failed and stopped runs:** earlier notebook revisions and the outputs of runs that stopped or were replaced. The study READMEs already describe them.
- **Run logs and records:** training logs, progress plots and per-fold tables from the neural-network and tree runs, and the records of the final run and of the final-test check.
- **Pictures of scan slices:** the review pictures and case sheets used to look at individual patients, by dataset case ID.
- **A data release with the trained models:** the final networks and tree, the saved predictions, masks and caches, which are too large for GitHub. They will be published separately and linked here.

Left out on purpose: the ISLES'24 scans, labels and clinical tables (download them from the dataset), a third-party brain atlas under its own licence (linked instead), and exact copies of files already here. [`INVENTORY.csv`](INVENTORY.csv) gives the status of every source.

## Where things came from

[`PROVENANCE.md`](PROVENANCE.md) lists every file and folder with its source and how it was made. [`docs/PUBLIC_COPY.md`](docs/PUBLIC_COPY.md) says what this public copy changed from the private record and why; [`PUBLIC_CHANGES.csv`](PUBLIC_CHANGES.csv) lists each changed file.

## Licences

- Code (the .py files, `tools/`, `research-system/code/` and the code cells of the notebooks): MIT ([`LICENSE`](LICENSE))
- Anything computed from ISLES'24 (run outputs, tables, notebook outputs, figures drawn from the data): CC BY-NC-SA 4.0, as the dataset requires ([`LICENSE-data-and-report`](LICENSE-data-and-report))
- Report, the project's own figures and the other written pages: CC BY-NC-SA 4.0 by the author's choice

## Credits

Partho Bhattacharya (University at Buffalo), undergraduate research project (REU) supervised by Prof. Mingchen Gao. The notebooks, their shared module and the report were generated with Claude (Anthropic) and ChatGPT (OpenAI) through the same review process: Claude drafted and tested each version, ChatGPT reviewed it, and Partho Bhattacharya decided the open questions.
