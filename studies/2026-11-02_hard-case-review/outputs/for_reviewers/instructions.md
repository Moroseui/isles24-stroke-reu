# Hard-case review: instructions for each judge

Post hoc exploratory review of development patients. Judges are LLM judges (Claude and ChatGPT) unless a person is named.

1. Use only this `for_reviewers` folder: `sheets/` (R01 onward; each patient has a main sheet and a montage) or `sheets_blind_PRIVATE.pdf`. Do **not** open `after_ratings_PRIVATE/` until every judge has submitted blind ratings.
2. Use only the answers listed for each question. Use 'not assessable' when the images shown do not let you decide, and the 'unavailable' or file answers when an image or mask is missing. Add a short note if needed.
3. Write your answers in a copy of `rating_form.csv` named `ratings_<judge>.csv`.
4. Afterwards you may look at the unblinded sheets and add notes in a separate column; do not change the blind answers.

Each main sheet shows a whole-brain projection (levels collapsed, so apparent overlap there is not actual overlap) and up to four axial slices chosen post hoc: from the reference infarct, the Tmax > 6 s region and, when an occlusion mask exists, the occlusion. The montage shows up to 12 selected infarct-bearing slices (its caption gives the count).
Threshold regions come from the 2 mm feature cache. 'Outside the threshold regions' is not the same as invisible on the scans.

## Questions

- **dwi_match**: Does the green reference outline match a bright lesion on the follow-up DWI?
  - matches | partly | does not match | unavailable (no DWI) | not assessable
- **pattern**: Pattern of the reference infarct (use the montage)
  - single territorial | several pieces, one territory | scattered pieces, more than one territory | small deep (lacunar-like) | other | not assessable
- **relation_to_tmax6**: Where does the reference infarct lie relative to the Tmax > 6 s region (red)? Judge on the slices, not the projection.
  - mostly inside | partly inside | mostly outside, same hemisphere | mostly outside, other hemisphere or territory | no Tmax > 6 s region | not assessable
- **tmax_map**: Admission Tmax map
  - clear deficit | patchy or noisy | does not cover the infarct slices | no visible deficit | unavailable (no Tmax map) | not assessable
- **occlusion**: Occlusion mask (yellow, CT angiogram; the card states its status)
  - present, plausible location | present, doubtful location | file present, mask empty | file not on Drive | not assessable
- **alignment**: Alignment of the follow-up DWI with the admission CT
  - good | minor offset | clear misalignment | unavailable (no DWI) | not assessable
- **early_ct_change**: Early hypodensity on the admission CT where the reference infarct lies
  - visible | unclear | not visible | not assessable
- **confidence**: Your confidence in this case's answers
  - high | medium | low
- **note**: free text (optional)

## Comparisons stated before any rating (shared-hard against comparison patients; counts, paired where possible)

- share with pattern = 'scattered pieces, more than one territory'
- share with relation_to_tmax6 = 'mostly outside' (either option)
- share with dwi_match = 'partly' or 'does not match'
- share with alignment = 'clear misalignment'
- share with tmax_map = 'patchy or noisy', 'does not cover the infarct slices' or 'no visible deficit'

Each comparison uses only cases with an assessed answer; 'not assessable', 'unavailable' and the file answers are excluded and counted, and the denominator is reported per question.
With 17 pairs these are descriptive. Agreement between judges is reported per question. This review can identify anatomical patterns and possible image or reference problems; it cannot establish a mechanism such as clot fragments moving during treatment.
