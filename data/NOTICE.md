# Data notice

No original ISLES'24 scan volume is copied into this repository; pictures show single slices (see below). Material here adapted from the dataset (processed maps or per-case tables built from it) is shared under CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/ . Code and the project's own results are covered by their own licences (see the repository's licence files).

## ISLES'24 (ischemic stroke)

- **Source:** ISLES'24 training release, Zenodo record 16813698 (version 3): https://zenodo.org/records/16813698 (DOI https://doi.org/10.5281/zenodo.16813698). Licence: CC BY-NC-SA 4.0, https://creativecommons.org/licenses/by-nc-sa/4.0/ .
- **Clinical tables:** no whole table is copied here; some per-case tables and pictures repeat a few values (see below). They come with the release at the record above; the notebooks download them with the scans.
- **Please cite both works:**
  1. de la Rosa, Su, Reyes et al. "ISLES'24: Final stroke infarct prediction with multimodal imaging and clinical data. Where do we stand?" *Medical Image Analysis* 116 (2027), 104362. https://doi.org/10.1016/j.media.2026.104362 (earlier version: arXiv 2408.10966).
  2. Riedel, de la Rosa et al. "ISLES'24 – A Real-World Longitudinal Multimodal Stroke Dataset." arXiv 2408.11142 (2024). Also described in *Radiology: Artificial Intelligence* 8(3):e250603 (2026), https://doi.org/10.1148/ryai.250603.

## Use

Material adapted from ISLES'24 may be used for **non-commercial** purposes only, with credit to the sources above, and adaptations of it that you share must carry the same licence. The licence covers copyright and database rights only; it gives no permission concerning the patients themselves. Do not attempt to identify any patient.

## Per-patient tables with recovery scores

Some study folders include per-patient tables that put a patient's segmentation results (Dice, volumes) next to their clinical values and recovery score (3-month mRS). They are listed in each folder's README and MANIFEST.csv. Read them with care:

- **Exploratory.** They were written to inspect and explain results, not to test a hypothesis. Patterns seen in them are leads, not findings.
- **Small groups.** Each covers a few patients (9, 13, 24 or 25), the 85 development patients with a 3-month mRS, or the 99 development patients. Differences between a handful of patients can arise by chance.
- **Dataset terms.** The values come from the ISLES'24 release and its clinical tables, under CC BY-NC-SA 4.0, with the credit and citations above. Patients are named only by the dataset's own case IDs (or labels such as T01). Do not attempt to identify any patient.

## Pictures of scan slices

The `drive-record/` folders of some studies hold pictures made during the work: single slices of patients' admission CT, CT angiography, perfusion maps and follow-up MRI, with outlines of the infarct and of the models' predictions, and review montages. They are adaptations of the ISLES'24 scans under the same licence. Before they were added, every picture was looked at: all show axial, coronal or sagittal slices cropped to the head, with no 3D surface views and no faces. Some slide pictures also print a case's age, NIHSS and mRS from the dataset's clinical tables next to its dataset case ID. These values come from the public ISLES'24 release; they were kept on 10 Dec 2026 because the licence allows it and they help a reader see what kind of case a picture shows. All 337 pages of the five scan-picture PDFs were also checked one by one: they label patients only by the project's own numbers (such as P14 or C03), print no age, NIHSS or mRS, and show no faces. Do not attempt to identify any patient.

## Changes from the original

No dataset file is copied whole. The ISLES'24-derived files are adaptations: scores and volumes computed from the scans, per-case tables that repeat some clinical values next to those results, and figures drawn from them. Where a file here was built from ISLES'24, its folder's README says how (for example resampling, feature extraction or per-case scoring). The dataset's Circle of Willis masks are not used.
