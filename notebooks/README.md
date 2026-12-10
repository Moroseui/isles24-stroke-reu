# Notebooks

Five Colab notebooks that rerun selected comparisons of the project on the public ISLES'24 training release (Zenodo record 16813698, version 3). Each one downloads what it needs, so none of the scans are stored here. They rerun the comparisons with a different procedure from the original study runs (three folds over all 148 usable cases), so they are not a new test of the project's results. The report's Part 8 explains what they cover.

| Notebook | What it asks | Runs on |
|---|---|---|
| [`isles24_repro_1_data_and_tree.ipynb`](isles24_repro_1_data_and_tree.ipynb) | Checks the release, makes the three folds and trains the tree | Processor; the 99 GB download and unpacking take hours |
| [`isles24_repro_2_network_vs_tree.ipynb`](isles24_repro_2_network_vs_tree.ipynb) | The neural network A1 against the tree, and their average, at the same amount marked | GPU; hours of training per fold, usually over more than one Colab session |
| [`isles24_repro_3_six_networks.ipynb`](isles24_repro_3_six_networks.ipynb) | Six networks (E6) against A1 alone | GPU; the most expensive, many Colab sessions per fold |
| [`isles24_repro_4_hard_patients.ipynb`](isles24_repro_4_hard_patients.ipynb) | Which patients A1 places badly: scattered infarcts, and blood flow left inside the infarct | Processor |
| [`isles24_repro_5_outcome.ipynb`](isles24_repro_5_outcome.ipynb) | How well admission data predict a good outcome at three months | Processor, a few minutes |

Run them in order: notebooks 2 to 5 use notebook 1's folds, and 4 uses notebook 2's network. Each notebook runs one fold by default; all three are optional. Each one prints its own results beside the project's earlier figures for comparison, with no pass or fail.

[`isles24_repro.py`](isles24_repro.py) is the shared module (version r1.47). Every notebook carries the same copy inside it, so the separate file is here only for reading.

**Names of the patient groups.** The notebooks use the earlier terms "first check" for the 25-patient interim test set and "second check" for the 24-patient final test set. The report and the study pages use the new names.

**Versions.** These are the version r1.47 notebooks, saved without outputs. The project ran every notebook privately on the full release, but the network training happened on earlier versions:

- **Notebook 2:** its network for each of the three folds was trained on a GPU with version r1.38. The final version has not been run on a GPU.
- **Notebook 3:** its five added networks for each fold were trained on a GPU, and the three folds combined, with version r1.46. The final version has not been run on a GPU.
- **Notebooks 1, 4 and 5:** first run with earlier versions, then checked on the final version on a processor. That check reused the saved tree predictions and measurements and redid only the processor steps, such as the summaries and notebook 5's small outcome models. It did not train the tree or the networks again, and it was not a fresh run from the start. Notebook 1's 8 expected figures and notebook 4's 11 matched at the printed rounding, and notebook 5 matched its earlier run.

The final version changes the summaries, the wording and the seed choice, not how the data are loaded, how the folds are dealt, how the networks are trained or how patients are scored. Checksums are in [`PROVENANCE.md`](../PROVENANCE.md).

**Licence.** The code (the module and the code cells) is under MIT; the notebooks' text and anything they compute from ISLES'24 are under CC BY-NC-SA 4.0. See the repository's README.
