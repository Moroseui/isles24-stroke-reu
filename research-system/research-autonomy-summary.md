# Summary: the research-autonomy backlog (September to October 2026)

A small private repository held one file, a backlog of tasks the research system could take on for the ISLES'24 work. It was written between 27 Sep and 6 Oct 2026. Most of its work did not lead anywhere that changed the results in this repository, so only this summary is kept here.

**How it worked.** Only the project owner decided what went on the list. The system could start work only on an item listed there, within that item's stated limits. A proposal or recommendation from the system never counted as approval. Two standing rules applied to every item: development patients only, and the interim and final test sets were never read, copied or uploaded.

**The six items:**
1. **Stock-take** (analysis only): read everything from Sprints 1 to 12b and report what each asked and found, what was established and what was tentative, and any errors. Then stop for review.
2. **Next-steps proposal** for Sprint 13, with a revised Sprint 13B notebook tested on synthetic data only.
3. **Sprint 13A:** run by hand in Colab; its aggregates were taken in. See `studies/2026-10-05_complementarity/`.
4. **Sprint 13B exhaustive screen:** repeat-run noise controls and several input-normalisation variants, with a fixed verdict rule, engineering checks first, a timed GPU benchmark, and spending caps per stage. See `studies/2026-10-16_sprint13b-screen/` and `studies/2026-10-16_sprint13b-interim/`.
5. **Directions review** (analysis only): rank new research directions, first independently, then against the owner's idea of size-specialist models.
6. **Directions diagnostics:** five development-only CPU checks from that review, written, reviewed and run through the system: placement against amount, small lesions, calibration, centre and coverage, and which admission data were available.

**Where this went.** The size-specialist and ensemble ideas fed into the later study folders (see `FIND.md`).
