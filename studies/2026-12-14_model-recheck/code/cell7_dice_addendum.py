# Cell 7 (added 14 Dec on Partho's yes): Dice of the new A1 and E6 masks against the follow-up labels, reusing this run's outputs (no new prediction)
import pandas as pd
LOCKED = f"{MIRROR}/LOCKED"
LABEL = "train/derivatives/{c}/ses-02/{c}_ses-02_space-ncct_lesion-msk.nii.gz"
NATIVE = {"interim-test": (f"{DRIVE}/final-run-PRIVATE/evaluate/per_patient_native_PRIVATE.csv", "c4f5ee16514c3ba06ee17bc69ca430284d7b4c29c59750887fe8eaa5b6bba37a"),
          "final-test": (f"{DRIVE}/reserve-check-PRIVATE/evaluate/per_patient_native_PRIVATE.csv", "4bfdce08c16faf04078cd11265c72c33e69923c4742a0cacb21b077f0d8150df")}
CARD_TABLE = {("interim-test", "A1"): 0.321, ("final-test", "A1"): 0.257, ("interim-test", "E6"): 0.317, ("final-test", "E6"): 0.268}
p7 = []
for s, (p, h) in NATIVE.items():
    ok = sha(p) == h; print(("ok   " if ok else "FAIL ") + f"{s}: recorded per-patient Dice file is the sealed one")
    if not ok: p7.append(s)
lab = {c: f"{LOCKED}/{LABEL.format(c=c)}" for c in ALL}
miss = [c for c in ALL if not os.path.exists(lab[c])]
off = [c for c in ALL if c not in miss and nib.load(lab[c]).shape[:3] != A1NEW[c].shape]     # header only
print(f"labels present: {len(ALL) - len(miss)} of {len(ALL)}; on the prediction grid (header only): {len(ALL) - len(miss) - len(off)}")
assert not p7 and not miss and not off, "setup for the Dice step did not check out; stopping before any label is read"
with open(f"{OUT}/label_reads_dice_addendum.json", "x") as fh:     # logged before reading
    json.dump({"purpose": "Dice of the re-check's new A1 and E6 masks against the follow-up labels, compared with the recorded evaluation; reuses run " + RUN_ID + "'s outputs, no new prediction",
               "utc": datetime.datetime.utcnow().isoformat() + "Z", "patients": len(ALL), "approved": "Partho, 14 Dec 06:51Z: measure Dice with the labels on this runtime"}, fh, indent=1)
def dice(a, b):
    s_ = int(a.sum() + b.sum()); return 1.0 if s_ == 0 else 2 * int((a & b).sum()) / s_
DR = []
for s in SETS:
    rec = pd.read_csv(NATIVE[s][0]).set_index(["recipe", "case"])["dice_native"]
    for c in CASES[s]:
        t = seg_of(lab[c]) > 0.5
        nm, _, _ = scored_masks(s, c)
        for name, new_mask in (("A1", A1NEW[c]), ("E6", E6NEW[c])):
            old = float(rec[(f"{name} native 0.5", c)])
            d_new = dice(new_mask, t); d_scored = dice(nm[f"{name} native 0.5"], t)
            DR.append({"set": s, "case": c, "recipe": name, "voxels_flipped": int((new_mask != nm[f"{name} native 0.5"]).sum()),
                       "dice_recorded": old, "dice_scored_mask_recomputed": d_scored, "dice_new": d_new, "abs_diff": abs(d_new - old)})
D = pd.DataFrame(DR)
D["scored_reproduces_record"] = (D.dice_scored_mask_recomputed - D.dice_recorded).abs() <= 1e-9
means = D.groupby(["set", "recipe"]).agg(recorded=("dice_recorded", "mean"), new=("dice_new", "mean"), largest_patient_change=("abs_diff", "max"),
                                          patients_changed=("abs_diff", lambda x: int((x > 0).sum())))
print("recomputing Dice from the scored masks reproduces the recorded value:", int(D.scored_reproduces_record.sum()), "of", len(D))
print(means.round(4).to_string())
ADD = {"run_id": RUN_ID, "utc": datetime.datetime.utcnow().isoformat() + "Z", "labels_opened": True, "new_prediction": False,
       "recorded_reproduced_from_scored_masks": f"{int(D.scored_reproduces_record.sum())} of {len(D)}",
       "dice": {f"{s} {r}": {"recorded_mean": round(float(means.loc[(s, r), "recorded"]), 6), "new_mean": round(float(means.loc[(s, r), "new"]), 6),
                             "mean_change": round(float(means.loc[(s, r), "new"] - means.loc[(s, r), "recorded"]), 6),
                             "card_value": CARD_TABLE[(s, r)], "new_mean_3dp_equals_card": round(float(means.loc[(s, r), "new"]), 3) == CARD_TABLE[(s, r)],
                             "patients_changed": int(means.loc[(s, r), "patients_changed"]), "largest_per_patient_change": float(means.loc[(s, r), "largest_patient_change"])}
                for s in SETS for r in ("A1", "E6")}}
with open(f"{OUT}/DICE_addendum_v2.json", "x") as fh: json.dump(ADD, fh, indent=1)
with open(f"{OUT}/per_patient_dice_addendum_PRIVATE.csv", "x") as fh: D.to_csv(fh, index=False)
print(json.dumps(ADD["dice"], indent=1))
print("written to Drive:", OUT)
