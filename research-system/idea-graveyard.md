# Idea graveyard

Every idea the research system took past scouting, with how far it got and why it stopped. Built from the system's ledger (latest state of each idea); the full ledger is in the concept-research-scout repository. Ideas on other public datasets, such as a chest CT dataset, are summarized here by title only. Scrutiny levels: SCOUTED < CRITIQUED < DEBATED < PROBED.

47 numbered ideas; 144 further scouted candidates are in the ledger only.

| Idea | Question | Furthest stage | Outcome | Why it stopped |
|---|---|---|---|---|
| idea-001 | Have lung nodule concept models been validated against radiologist opinion rather than against disease? | DEBATED | REJECTED | DATA_INSUFFICIENT: Zinovev et al. 2012, J Digit Imaging 25:423-436 (DOI 10.1007/s10278-011-9445-3) VERIFIED by reading the paper: diagnosis file is patient-level, numbering... |
| idea-002 | Dermoscopic concepts predicted from non-dermoscopic photographs: genuine visibility or shortcut? | DEBATED | PAUSED |  |
| idea-003 | Does BI-RADS concept intervention survive realistic clinician behaviour, and does it beat simply reading the BI-RADS category? | DEBATED | REJECTED | DATA_ACCESS: no public dataset/checkpoint supports image-predicted BI-RADS descriptors with pre/post-intervention evaluation |
| idea-004 | The free test-retest experiment already inside a public chest CT dataset: duplicate reconstructions of the same acquisition | PROBED | ACTIVE |  |
| idea-005 | Eight named characteristics, or three latent ones? Discriminant validity of the LIDC concept vocabulary | DEBATED | REJECTED | ANNOTATION_PROVENANCE: LIDC unblinded-phase reads are not independent measurement methods |
| idea-006 | Ask the chest-CT foundation model to diagnose a volume with no patient in it | DEBATED | PAUSED |  |
| idea-007 | The same patient, twice, ten minutes apart, differing only in how much air is in the lungs | DEBATED | ACTIVE |  |
| idea-008 | Two papers say Sybil's residual signal is the background, one of them names emphysema, and neither measured it | DEBATED | ACTIVE |  |
| idea-009 | Murray's cube law says how a branching tree should be built - ask whether the risk model is reading the lung's departure from it | DEBATED | REJECTED | IDENTIFIABILITY_FAILURE: neither association nor synthetic deletion identifies reliance on natural pruning/Murray-exponent variation |
| idea-010 | Cardiomegaly on a CT report is admitted gestalt - ask whether the model has quietly turned it into millilitres | DEBATED | REJECTED | CIRCULARITY: loader collapse: occupancy proportional to volume, no independent contrast |
| idea-011 | Forensic anthropologists age a skeleton by its rib cartilage - ask whether an unguided CT model found the same clock | DEBATED | PAUSED |  |
| idea-012 | Two papers say Sybil's residual is the background and name emphysema; neither measured the heart calcium sitting in the same scan | DEBATED | PAUSED |  |
| idea-013 | CT-CLIP has two calcification labels - coronary and arterial - so it can be asked whether it localises calcium or just sees hyperdensity | DEBATED | SHORTLISTED |  |
| idea-014 | The knee-pain model may be reading trabecular stress architecture that KL grade throws away | DEBATED | PAUSED |  |
| idea-015 | A breast-cancer risk model may be reading the arteries as a vascular clock | DEBATED | REJECTED |  |
| idea-016 | The PE model may read contrast flowing backward as a pressure gauge | DEBATED | REJECTED | IDENTIFIABILITY_FAILURE: cannot separate right-heart physiology from power-injector protocol in any obtainable CTPA cohort |
| idea-017 | A lung-cancer model may be reading a mechanically remodeled trachea | DEBATED | SHORTLISTED |  |
| idea-018 | The brain-tumor prognosticator may be weighing the chewing muscle | DEBATED | REJECTED | DATA_ACCESS: debate: Provide both an openly runnable frozen GRASP checkpoint with exact preprocessing and an obtainable survival-linked serial cohort retaining bilateral... |
| idea-019 | The fibrosis model may be counting holes at the pleural edge | DEBATED | SHORTLISTED |  |
| idea-020 | A spreading front inside the perfusion deficit | DEBATED | REJECTED | IDENTIFIABILITY_FAILURE: debate: Re-enter as a successor only after a positive sensitivity-qualified Stage-0 association and a validated invariance or mechanistic design that... |
| idea-021 | The healthy hemisphere is the ruler | DEBATED | SHORTLISTED |  |
| idea-022 | Does the model mistake the end of the scan for the end of the bolus? | DEBATED | PAUSED |  |
| idea-023 | Little's law in the penumbra: the model may be reading the vasodilatory counterattack | PROBED | PAUSED |  |
| idea-024 | The capillary traffic jam hidden behind the same mean transit time | DEBATED | REJECTED | DATA_ACCESS: debate: Reopen only if an obtainable performant raw-CTP model, a validated LVO measurement separating macrovascular dispersion from capillary transit-time... |
| idea-025 | The scan is also an actigraph: the model may be reading how much the patient moved | DEBATED | PAUSED |  |
| idea-026 | A spreading front inside the perfusion deficit | SCOUTED | REJECTED |  |
| idea-027 | When vanished sulci mean rescue, not death | DEBATED | REJECTED | DATA_ACCESS: debate: Reopen idea 027 only if an independently existing, frozen, non-trivially performing final-infarct checkpoint is verified from its executable path to... |
| idea-028 | The blood's grayscale oxygen gauge | DEBATED | REJECTED | IDENTIFIABILITY_FAILURE: debate: Obtain an untouched treatment-characterized cohort concretely linked to ISLES'24, a frozen NCCT-inclusive final-infarct model, and temporally... |
| idea-029 | The ground truth remembers the algorithm that drafted it | DEBATED | REJECTED | IDENTIFIABILITY_FAILURE: debate: Obtain the exact archived pre-correction masks and generation provenance, then use a frozen design that isolates training-label exposure while... |
| idea-030 | The ground truth was drawn on a swollen brain | DEBATED | REJECTED | IDENTIFIABILITY_FAILURE: debate: Obtain independently validated acute-space corrected lesion labels that isolate local swelling displacement beyond CSF clipping, then test them in a... |
| idea-031 | The vascular detour the segmentation model can see | SCOUTED | REJECTED | DATA_ACCESS: keystone screen: Per-case occlusion masks and CoW pseudolabels exist, but the release contains no distal-vessel labels, so the distal collateral-reach... |
| idea-032 | The arterial network's spare route | DEBATED | REJECTED | IDENTIFIABILITY_FAILURE: debate: Obtain a primary-source-validated per-case measurement of functional communicating-artery flow for the same ISLES'24 cases and a design that... |
| idea-033 | Did preprocessing teach the winner to read the disappearing insular ribbon? | DEBATED | REJECTED | IDENTIFIABILITY_FAILURE: debate: Register a new injury-state candidate only if an obtainable acquisition-time viability reference independent of the follow-up infarct mask supports... |
| idea-034 | The edge of the map: the benchmark scores terra incognita | DEBATED | REJECTED | IDENTIFIABILITY_FAILURE: debate: Inspect an obtainable frozen checkpoint and verify an explicit support/valid-mask channel varied independently during training enough to support an... |
| idea-035 | The skull is a fixed-volume pressure vessel | DEBATED | REJECTED | IDENTIFIABILITY_FAILURE: debate: Obtain a natural paired or source-validated design with independently measured intracranial compliance and mechanically observed swelling or... |
| idea-036 | Does the model bring a vascular map to the scan? | DEBATED | REJECTED | IDENTIFIABILITY_FAILURE: debate: Obtain held-out audited-model predictions on a cohort with independently measured patient-specific perfusion territories that dissociate from the... |
| idea-037 | The scan remembers which hospital took it | DEBATED | REJECTED | IDENTIFIABILITY_FAILURE: debate: Register a new successor only after primary evidence validates the exact frozen noise-transfer operator on obtainable paired or phantom acquisitions... |
| idea-038 | Does the model price the last mile of blood delivery? | DEBATED | REJECTED | IDENTIFIABILITY_FAILURE: debate: Provide a new measurement design that independently manipulates a validated arterial-border variable while holding coordinate and effective... |
| idea-039 | Does the model trust tissue that obeys the flow equation? | DEBATED | SHORTLISTED |  |
| idea-040 | The pressure history written in a winding artery | DEBATED | PAUSED |  |
| idea-041 | The roughness of a heartbeat through starved tissue | DEBATED | SHORTLISTED |  |
| idea-042 | Delay is not dispersion | DEBATED | SHORTLISTED |  |
| idea-043 | What the winner's brain window revealed | SCOUTED | REJECTED | EFFECT_UNREACHABLE: keystone screen: Wrong keystone: the winner did not ingest NCCT, so its output cannot use NCCT gray-to-white attenuation; HU/GWR stability itself remains... |
| idea-044 | The old stroke inside the new forecast | DEBATED | REJECTED | IDENTIFIABILITY_FAILURE: debate: Add an independently validated brain-reserve measurement or intervention with a prespecified contrast that separates reserve use from age,... |
| idea-045 | Tissue-normalized joint CBV/MTT compensation at matched flow | PROBED | PAUSED |  |
| idea-046 | Who carries the band-2/3 reversal, and do the carriers differ clinically? | PROBED | ACTIVE |  |
| idea-047 | The keystone ten meet the clinic: is estimator dominance clinically marked or clinically silent? | PROBED | ACTIVE |  |
