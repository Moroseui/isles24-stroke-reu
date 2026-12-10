# A1_pnorm_v2 source; exact accepted input reference is bound below.
def config_hash(cfg: dict) -> str:
    return hashlib.sha256(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:12]
def dice(a, b):
    a, b = a.astype(bool), b.astype(bool)
    s = a.sum() + b.sum()
    return 1.0 if s == 0 else float(2.0 * (a & b).sum() / s)
def load_cache(path, expect_hash, expect_case=None):
    with np.load(path, allow_pickle=False) as z:
        meta = json.loads(str(z['meta']))
        need(meta.get('schema') == CACHE_SCHEMA and meta.get('config_hash') == expect_hash,
             'Scoring cache schema/config mismatch')
        need(expect_case is not None and meta.get('case') == expect_case, 'Scoring case mismatch')
        shape = tuple(int(v) for v in z['mask_shape']); n = int(np.prod(shape))
        mask = np.unpackbits(z['mask'])[:n].reshape(shape).astype(bool)
        truth = np.unpackbits(z['lesion_full'])[:n].reshape(shape).astype(bool)
        affine = z['affine']; ml = float(z['voxel_ml'])
        need(affine.shape == (4,4) and np.isfinite(affine).all() and ml == .008,
             'Scoring geometry mismatch')
        return dict(shape=shape, mask=mask, lesion_full=truth, affine=affine, voxel_ml=ml, meta=meta)
def official_lesion_metrics(truth, pred, empty_value=1.0):
    """Exact semantics of the pinned official `compute_dice_f1_instance_difference`: 26-connected components (cc3d default) on truth and
    prediction; overlapping (truth, pred) component pairs scored by IoU, sorted descending, matched greedily one-to-one when IoU >= 0.2;
    F1 = TP / (TP + 0.5 FP + 0.5 FN); lesion-count difference = |n_truth - n_pred|; Dice = global binary Dice; both-empty -> empty_value."""
    from scipy.ndimage import label as _lab
    truth = np.asarray(truth).astype(bool); pred = np.asarray(pred).astype(bool); s = np.ones((3, 3, 3), bool)
    lt, nt = _lab(truth, structure=s) if truth.any() else (np.zeros(truth.shape, np.int32), 0); lp, npd = _lab(pred, structure=s) if pred.any() else (np.zeros(pred.shape, np.int32), 0)
    count_diff = abs(nt - npd)
    if nt == 0 and npd == 0: return float(empty_value), int(count_diff), float(empty_value)
    inter = float((truth & pred).sum()); dsc = 2 * inter / (truth.sum() + pred.sum()) if (truth.sum() + pred.sum()) > 0 else float(empty_value)
    pairs = []
    if nt and npd:
        both = truth & pred; rl, pl = lt[both], lp[both]; combos = np.unique(np.stack([rl, pl], 1), axis=0) if both.any() else np.zeros((0, 2), int)
        vt = np.bincount(lt.ravel()); vp = np.bincount(lp.ravel())
        for r, p in combos:
            i = float(((lt == r) & (lp == p)).sum()); u = float(vt[r] + vp[p] - i); pairs.append((i / u if u > 0 else 0.0, int(r), int(p)))
    pairs.sort(key=lambda x: -x[0]); mr, mp, tp = set(), set(), 0
    for iou, r, p in pairs:
        if r in mr or p in mp: continue
        if iou >= 0.2: mr.add(r); mp.add(p); tp += 1
    fp, fn = npd - tp, nt - tp; f1 = 0.0 if tp == 0 else tp / (tp + 0.5 * fp + 0.5 * fn)
    return float(f1), int(count_diff), float(dsc)
def asd_mm(pred, truth, spacing):
    # pooled bidirectional nearest-boundary distances; undefined when either mask is empty
    if pred.sum() == 0 or truth.sum() == 0: return np.nan
    def surface(m): return m & ~binary_erosion(m)
    sp, st = surface(pred), surface(truth); dt_t = distance_transform_edt(~st, sampling=spacing); dt_p = distance_transform_edt(~sp, sampling=spacing)
    return float(np.concatenate([dt_t[sp], dt_p[st]]).mean())
def patient_scores(c, p, pred):
    truth = c["lesion_full"]; mask = c["mask"]; ml = c["voxel_ml"]
    tp = int((pred & truth).sum()); fp = int((pred & ~truth).sum()); fn = int((~pred & truth).sum()); tn = int((~pred & ~truth & mask).sum())
    dsc = 2 * tp / (2 * tp + fp + fn) if (2 * tp + fp + fn) > 0 else 1.0
    tv, pv = float(truth.sum() * ml), float(pred.sum() * ml); lf1, cdiff, _ = official_lesion_metrics(truth, pred, empty_value=1.0)
    y = truth[mask].astype(int); mask_pos, mask_neg = int(y.sum()), int(y.size - y.sum()); auc = float(roc_auc_score(y, p)) if 0 < mask_pos < y.size else np.nan; ap = float(average_precision_score(y, p)) if 0 < mask_pos < y.size else np.nan   # undefined when the mask holds no lesion voxel (or no non-lesion voxel)
    cov = float((truth & mask).sum() / truth.sum()) if truth.sum() else np.nan; bound = 2 * cov / (1 + cov) if truth.sum() else np.nan
    return {"dice": dsc, "f1_voxel": dsc, "precision": tp / (tp + fp) if (tp + fp) else np.nan, "recall": tp / (tp + fn) if (tp + fn) else np.nan, "specificity": tn / (tn + fp) if (tn + fp) else np.nan,
            "lesion_ml": tv, "pred_ml": pv, "abs_vol_err_ml": abs(pv - tv), "signed_vol_err_ml": pv - tv, "lesion_ge5ml": tv >= 5.0, "pred_empty": bool(pred.sum() == 0), "truth_empty": bool(truth.sum() == 0),
            "lesion_f1": lf1, "lesion_count_diff": cdiff, "asd_mm": asd_mm(pred, truth, VOXEL_MM), "fm_auroc": auc, "fm_avg_precision": ap,
            "lesion_coverage_by_mask": cov, "lesion_ml_outside_mask": float((truth & ~mask).sum() * ml), "mask_dice_bound": bound, "mask_pos": mask_pos, "mask_neg": mask_neg, "tp": tp, "fp": fp, "fn": fn}
def _fx():
    z = lambda: np.zeros((6, 6, 3), bool); out = {}
    t = z(); p = z(); out["both_empty"] = official_lesion_metrics(t, p)[:2]
    t = z(); t[1:3, 1:3, 1] = 1; p = z(); out["truth_only"] = official_lesion_metrics(t, p)[:2]
    t = z(); t[0, 0, 0] = 1; t[1, 1, 1] = 1; p = z(); p[0, 0, 0] = 1; p[1, 1, 1] = 1; out["diagonal_contact_one_piece"] = official_lesion_metrics(t, p)[:2]
    t = z(); t[0:4, 0:4, 1] = 1; p = z(); p[0:2, 0:4, 1] = 1; p[3:4, 0:4, 1] = 1; out["truth_one_pred_two_split"] = official_lesion_metrics(t, p)[:2]
    t = z(); t[0:2, 0:6, 1] = 1; p = z(); p[0:2, 0:6, 1] = 1; p[3:5, 0:6, 1] = 1; out["one_matched_one_fp"] = official_lesion_metrics(t, p)[:2]
    t = z(); t[0:5, 0, 0] = 1; p = z(); p[0:1, 0, 0] = 1; out["iou_0.2_boundary"] = official_lesion_metrics(t, p)[:2]
    return out
def coverage_support(values,brain,coverage=None):
 values=np.asarray(values)
 brain=np.asarray(brain,dtype=bool)
 if values.shape!=brain.shape:
  raise ValueError('brain shape mismatch')
 support=brain&np.isfinite(values)
 if coverage is not None:
  coverage=np.asarray(coverage)
  if coverage.shape!=values.shape or not np.isfinite(coverage).all()or(not np.isin(coverage,[0,1]).all()):
   raise ValueError('invalid spatial coverage mask')
  support&=coverage.astype(bool)
 return(support,{'coverage_known':coverage is not None,'brain_n':int(brain.sum()),'support_n':int(support.sum()),'nonfinite_in_brain':int((brain&~np.isfinite(values)).sum())})
def zscore_in_brain(x,brain):
 x=np.asarray(x,dtype=float)
 support,_=coverage_support(x,brain)
 v=x[support]
 out=np.zeros_like(x,dtype=np.float32)
 m,s=(float(v.mean()),float(v.std()))if v.size else(0.0,0.0)
 su=max(s,ZSCORE_MIN_SD)
 rec={'mean':m,'sd':s,'sd_used':su,'n':int(v.size),'fallback':None}
 if not v.size or s<1e-06:
  rec['fallback']='empty support'if not v.size else'constant support'
  return(out,rec)
 out[support]=(v-m)/su
 rec.update({'fallback':'SD floored'if s<ZSCORE_MIN_SD else None,'z_min':float(out[support].min()),'z_max':float(out[support].max())})
 return(out,rec)
def histeq_in_brain(x,brain,nbins=None):
 x=np.asarray(x,dtype=float)
 support,_=coverage_support(x,brain)
 v=x[support]
 out=np.zeros_like(x,dtype=np.float32)
 if not v.size or float(v.std())<1e-06:
  return(out,{'fallback':'empty support'if not v.size else'constant support','n':int(v.size)})
 if np.any((v<0)|(v>1)):
  raise ValueError('histogram input must be windowed to [0,1]')
 bins=HISTEQ_BINS if nbins is None else nbins
 hist,edges=np.histogram(v,bins=bins,range=(0.0,1.0))
 cdf=np.cumsum(hist).astype(float)
 cdf/=cdf[-1]
 out[support]=np.interp(v,(edges[:-1]+edges[1:])/2,cdf)
 return(out,{'fallback':None,'n':int(v.size),'share_at_window_floor':float((v<=1e-06).mean()),'share_at_window_ceiling':float((v>=1-1e-06).mean())})
def window01(v, lo, hi):
    v = np.where(np.isfinite(v), v, lo); return ((np.clip(v, lo, hi) - lo) / (hi - lo)).astype(np.float32)
def _pnorm_channel(v, kind, levels, brain):
    valid = np.isfinite(v) & ((v > 0) if kind in ("cbf", "cbv", "mtt") else (v >= 0))
    rec = {"level": None, "n": 0, "median": None, "mad": None, "sd": None, "scale": None, "fallback": "window", "clip_low": None, "clip_high": None}
    ref = None
    for level, base in levels:
        r_ = base & valid
        if int(r_.sum()) >= PNORM_NN["min_ref_voxels"]: ref = r_; rec["level"] = level; break
    if ref is not None:
        vals = v[ref]; med = float(np.median(vals)); mad = float(np.median(np.abs(vals - med))); sd = float(np.std(vals)); ms = PNORM_NN["min_scale"][kind]
        scale, fb = (1.4826 * mad, "MAD") if np.isfinite(mad) and 1.4826 * mad >= ms else ((sd, "SD") if np.isfinite(sd) and sd >= ms else (None, "window"))
        rec.update({"n": int(ref.sum()), "median": med if np.isfinite(med) else None, "mad": mad, "sd": sd, "scale": scale, "fallback": fb})
        if scale is not None and np.isfinite(med):
            z = (np.where(np.isfinite(v), v, med) - med) / scale; zc = PNORM_NN["clip_z"]; zb = z[brain]
            rec.update({"clip_low": float(np.mean(zb < -zc)), "clip_high": float(np.mean(zb > zc))})
            return ((np.clip(z, -zc, zc) + zc) / (2 * zc)).astype(np.float32), rec
        rec["fallback"] = "window"
    return window01(v, *WINDOWS[kind]), rec
def transform_case(arrays, arm):
 channels = channels_for(arm)
 brain = np.asarray(arrays['brain']) > 0.5
 maps = {k: np.asarray(arrays[k], dtype=np.float32) for k in BASE6}
 need(brain.any() and all(v.shape == brain.shape for v in maps.values()), 'E025')
 all_zero = np.all([np.nan_to_num(maps[k]) == 0 for k in PERF_KINDS], axis=0)
 t = maps['tmax']
 levels = [('brain with Tmax <= 6 s', brain & np.isfinite(t) & (t >= 0) &
               (t <= PNORM_NN['tmax_delayed_s']) & ~all_zero),
              ('whole brain', brain & ~all_zero)]
 outputs, qc = {}, {}
 for ch in channels:
  v = maps[ch]
  _, record = coverage_support(v, brain)
  if ch not in PERF_KINDS:
   x = window01(v, *WINDOWS[ch])
   record.update(window=list(WINDOWS[ch]), normalization='fixed window')
  else:
   x, rec = _pnorm_channel(v, ch, levels, brain)
   invalid = ~np.isfinite(v) | ((v <= 0) if ch in ('cbf','cbv','mtt') else (v < 0))
   if ch in PERF_KINDS:
    invalid |= all_zero
   x = np.where(invalid, 0.0, x).astype(np.float32)
   record.update(rec, nodata_share=float(invalid[brain].mean()),
                          normalization='patient reference',
                          reference_provenance='admission Tmax/brain; zero-vector convention')
  x = (x * brain).astype(np.float32)
  need(np.isfinite(x).all() and float(x[brain].std()) >= 1e-6, 'E034')
  record['prepared_sd'] = float(x[brain].std())
  outputs[ch], qc[ch] = x, record
 return outputs, qc
K_DJ='dataset.json'
K_3F='3d_fullres'
K_P='preprocessing'
K_ACMC='A1_ct_maps_cta'
K_SFJ='splits_final.json'
K_AM='A1_pnorm_v2'
K_EP='execution_plan'
K_V='validation'
K_LF='lesion_full'
K_MS='module_sha256'
K_BH='baseline_handoff'
K_BPJ='baseline/plans.json'
K_BHJ='baseline/handoff.json'
K_NS='normalization_schemes'
K_C='configurations'
K_N='NoNormalization'
K_DFJ='dataset_fingerprint.json'
K_PN='plans_name'
K_ICS='input_contract_sha256'
K_SS='split_sha256'
K_PI='preprocessing_id'
K_ES='environment_sha256'
K_SCS='source_capture_sha256'
K_LW='loader_wait'
K_PS='plans_sha256'
K_CS='cohort_sha256'
K_TI='training_iterations'
K_VI='validation_iterations'
K_FIPPC='foreground_intensity_properties_per_channel'
from pathlib import Path
import hashlib,json,math,os,time,unittest,tempfile,copy,importlib
BASE_PLANS_SHA256='532aa8160bf0db6c83ceeb0c1456d3bf6f2f7b528cdb0a9586866ac724de92d0'
BASE_HANDOFF_SHA256='5a5649e12a568ce99c8c2b4abd88732d07a862d44c32da9f1ddfc599699ddb01'
RUN_ID='colab-arm-b9d64a3c09b799bc10b0eba7'
PARTITIONS_SHA256='2c197a9addf40af4d75dd220a095b62130b0ca58ffbe5dce8eb73dff570f64f8'
COHORT_SHA256='45c5746f60e2275383a2c4f4096295fe7a171da85a73737c5a35a8cc6fc9fe86'
SPLIT_SHA256='d339296ca3b1672fc744e14188b36c1860b379a38b807eca67d8b73038007c86'
WINDOWS={'ncct':(0,80),'cbf':(0,35),'cbv':(0,10),'mtt':(0,20),'tmax':(0,7),'cta':(0,90)}
BASE6=('ncct','cbf','cbv','mtt','tmax','cta')
PERF_KINDS=('cbf','cbv','mtt','tmax')
ZSCORE_MIN_SD=0.01
HISTEQ_BINS=256
VOXEL_MM=(2.0,2.0,2.0)
PNORM_NN={'tmax_delayed_s':6.0,'min_ref_voxels':20000,'min_scale':{'cbf':0.7,'cbv':0.2,'mtt':0.4,'tmax':0.14,'ncct':1.6},'clip_z':5.0}
FEATURE_CFG={'target_mm':2.0,'vessel_pct':98.0,'core_thr':0.3,'penumbra_tmax':6.0,'schema':'isles24-features-2mm-v2'}
import glob,traceback,uuid
CACHE_SCHEMA='isles24-features-2mm-v2'
import os,json,time,glob,uuid,datetime
BASE_INPUT_SHA256='b84b5f872711720d16b6d7f8858b3bff65a0543ff0580195eaf228f20878c0b2'
import types
TRAINER_SOURCE_SHA256="7096efb2040135eb60df3c8bf39cdbcc373e299671fcee365b3aff2f4da4dfbd"
class InputError(RuntimeError):
 pass
def jsonb(obj):return(json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False)+'\n').encode('utf-8')
def sha_bytes(b):return hashlib.sha256(b).hexdigest()
def file_info(path):
 p=Path(path);h=hashlib.sha256();n=0
 with p.open('rb')as f:
  for b in iter(lambda:f.read(1048576),b''):
   h.update(b);n+=len(b)
 return{'sha256':h.hexdigest(),'bytes':n}
def need(test,message):
 if not test:raise InputError(message)
def digest(value):return isinstance(value,str)and len(value)==64 and all((c in'0123456789abcdef'for c in value))
def rooted(root,relative):
 root=Path(root).resolve();r=Path(relative);need(not r.is_absolute()and r.parts and('..'not in r.parts),'E001');p=root/r;need(p.resolve().is_relative_to(root),'E002');need(not any((x.is_symlink()for x in[p,*p.parents]if x!=root.parent)),'E003');return p
def read_verified(root,desc):
 need(set(desc)=={'path','sha256','bytes'},'E004');need(digest(desc['sha256'])and type(desc['bytes'])is int and(desc['bytes']>0),'E005');p=root.read(desc)if isinstance(root,DriveInputs)else rooted(root,desc['path']);need(file_info(p)=={k:desc[k]for k in('sha256','bytes')},'E006');return p
def put_once(root,rel,data):
 p=rooted(root,rel);p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb')as f:f.write(data)
 return file_info(p)
def split_document(partitions,expected_count=99):
 need(isinstance(partitions,dict),'E007');keys=[k for k in partitions if k.startswith('101_')];need(set(keys)=={f'101_{k}'for k in range(5)},'E008');out=[];held=[]
 for k in range(5):
  row=partitions[f'101_{k}'];tr=row['train'];va=row['held'];need(isinstance(tr,list)and isinstance(va,list)and tr and va,'E026');need(all((isinstance(x,str)and x and('/'not in x)and('\\'not in x)and(x not in('.','..'))for x in tr+va)),'E027');need(len(tr)==len(set(tr))and len(va)==len(set(va))and(not set(tr)&set(va)),'E028');out.append({'train':sorted(tr),'val':sorted(va)});held+=va
 need(len(held)==len(set(held))==expected_count,'E009')
 for row in out:need(set(row['train'])==set(held)-set(row['val']),'E029')
 return out
def _load_science():
 global np,pd,nib,resample_from_to,distance_transform_edt,binary_erosion,roc_auc_score,average_precision_score;import numpy as np;import pandas as pd;import nibabel as nib;from nibabel.processing import resample_from_to;from scipy.ndimage import distance_transform_edt,binary_erosion;from sklearn.metrics import roc_auc_score,average_precision_score
def verify_files(out,done_steps):
 known={}
 for step,files in done_steps.items():
  need(isinstance(step,str)and isinstance(files,dict)and files,'E033')
  for rel,info in files.items():
   need(isinstance(info,dict)and set(info)=={'sha256','bytes'}and digest(info['sha256'])and(type(info['bytes'])is int)and(info['bytes']>0),'E039');need(rel not in known,'E040');need(file_info(rooted(out,rel))==info,'E041');known[rel]=info
 return known
def commit_step(root,ctx,step,files):
 need(step not in ctx.get('completed_steps',{}),'E020');old=verify_files(root,ctx.get('completed_steps',{}));need(files and(not set(files)&set(old)),'E021');rows_out={r:file_info(rooted(root,r))for r in sorted(files)};ctx['checkpoint'](step,rows_out);ctx.setdefault('completed_steps',{})[step]=rows_out;return rows_out
def load_frozen_partitions(ctx):
 f=ctx['frozen_partitions'];need(f['sha256']==PARTITIONS_SHA256,'E022');parts=read_meta(ctx,f);splits=split_document(parts);need(sha_bytes(jsonb(splits))==SPLIT_SHA256,'E024');return splits
def channels_for(arm):
 need(arm==K_AM,'Wrong arm');return BASE6
def validate_full_folds(table,held):
 expected=[(c,k,101)for k in range(5)for c in held.get(k,[])]
 if set(held)!=set(range(5))or any(not held[k]for k in range(5))or len(expected)!=99 or len({r[0]for r in expected})!=99:raise ValueError('Invalid frozen membership')
 if not {'case','fold','shuffle'}<=set(table.columns)or len(table)!=99 or table.case.duplicated().any():raise ValueError('Invalid rows')
 if set(table[['case','fold','shuffle']].itertuples(index=False,name=None))!=set(expected):raise ValueError('Fold membership mismatch')
def verdict_from_intervals(base_ci,repeat_ci,complete=True):
 rows=[]
 for ci in(base_ci,repeat_ci):
  try:
   if isinstance(ci,(str,bytes))or len(ci)!=3:raise ValueError('Invalid interval')
   v=[float(x)for x in ci]
  except(TypeError,ValueError):raise ValueError('Invalid interval')
  if not all(math.isfinite(x)for x in v)or not v[1]<=v[0]<=v[2]:raise ValueError('Invalid interval')
  rows.append(v)
 if not complete:return 'provisional'
 if all(v[1]>0 for v in rows):return 'better'
 if all(v[2]<0 for v in rows):return 'worse'
 return 'no clear difference'
def source_paths(case,with_ctp=False):
 need(isinstance(case,str)and case and('/'not in case)and('\\'not in case)and(case not in('.','..')),'E043');d=f'train/derivatives/{case}';paths={k:f'{d}/ses-01/perfusion-maps/{case}_ses-01_space-ncct_{k}.nii.gz'for k in PERF_KINDS};paths.update(ncct=f'train/raw_data/{case}/ses-01/{case}_ses-01_ncct.nii.gz',cta=f'{d}/ses-01/{case}_ses-01_space-ncct_cta.nii.gz',lesion=f'{d}/ses-02/{case}_ses-02_space-ncct_lesion-msk.nii.gz',brain=f'brainmask/{case}_brainmask.nii.gz');need(not with_ctp,'4D CTP not released');return paths
def input_manifest(ir,ctx,sel):
 splits=membership_guard(ctx);cases=sorted(c for row in splits for c in row['val'])
 need(not ir.verify()['missing'],'Frozen input missing')
 def desc(rel):return dict(path=rel,**ir.inventory[rel])
 mapped={'cases':{c:{k:desc(v)for k,v in dict(source_paths(c),cache=f'feature-cache-2mm-v2/{c}.npz').items()}for c in cases},'baseline_plans':desc(K_BPJ),K_BH:desc(K_BHJ)}
 need(mapped['baseline_plans']['sha256']==BASE_PLANS_SHA256 and mapped[K_BH]['sha256']==BASE_HANDOFF_SHA256,'Baseline binding')
 h=readjson(read_verified(ir,mapped[K_BH]).read_bytes())
 need(h['smoke']is False and h['arm']==K_ACMC and sorted(h['cases'])==cases and h['splits']==splits,'Baseline membership mismatch')
 return mapped
def _native_paths(raw,pre,results):os.environ.update(nnUNet_raw=str(raw),nnUNet_preprocessed=str(pre),nnUNet_results=str(results),nnUNet_n_proc_DA=os.environ.get('COLAB_DA_WORKERS','2'))
def _load_case_sources(ir,sources,arm):
 needed=set(BASE6)|{'brain','lesion','cache'};channels_for(arm);need(set(sources)==needed,'E051');paths={k:read_verified(ir,sources[k])for k in needed};ref=nib.load(str(paths['ncct']));arrays={}
 for k in needed-{'cache'}:
  img=nib.load(str(paths[k]));arr=np.asanyarray(img.dataobj)
  if arr.ndim==4 and(arr.shape[-1]==1):arr=arr[...,0]
  need(arr.shape[:3]==ref.shape[:3]and np.allclose(img.affine,ref.affine,atol=0.001,rtol=0),'E080');need(arr.ndim==3,'E081');arrays[k]=arr
 brain=arrays['brain']>0.5;ml=float(brain.sum()*np.prod(ref.header.get_zooms()[:3])/1000);need(400<=ml<=2500,'E052');need(np.isfinite(arrays['brain']).all()and np.isfinite(arrays['lesion']).all(),'E053');return(ref,arrays,paths)
def _dataset_name(arm):
 channels_for(arm);return 'Dataset734_ISLES24_'+arm
def prep_paths(root,arm):
 ds=_dataset_name(arm);return(Path(root)/'raw'/ds,Path(root)/'preprocessed'/ds)
def _case_raw(ir,out,ctx,case,sources,arm):
 ref,arrays,paths=_load_case_sources(ir,sources,arm);x,qc=transform_case(arrays,arm);cache=load_cache(str(paths['cache']),config_hash(FEATURE_CFG),case);truth=arrays['lesion']>0.5;mapped=resample_from_to(nib.Nifti1Image(truth.astype(np.uint8),ref.affine),(cache['shape'],cache['affine']),order=0).get_fdata()>0.5;need(dice(mapped,cache[K_LF])>=0.999,'E054');raw,pre=prep_paths(out,arm);written=[]
 for i,(ch,arr)in enumerate(x.items()):
  p=raw/'imagesTr'/f'{case}_{i:04d}.nii.gz';p.parent.mkdir(parents=True,exist_ok=True);need(not p.exists(),'E082');nib.save(nib.Nifti1Image(arr,ref.affine),str(p));written.append(p)
 p=raw/'labelsTr'/f'{case}.nii.gz';p.parent.mkdir(parents=True,exist_ok=True);need(not p.exists(),'E055');nib.save(nib.Nifti1Image(truth.astype(np.uint8),ref.affine),str(p));written.append(p);q=Path(out)/'qc'/f'{case}.json';put_once(out,q.relative_to(out).as_posix(),jsonb({'channels':qc,'source_cache_dice':float(dice(mapped,cache[K_LF])),'brain_ml':float((arrays['brain']>0.5).sum()*np.prod(ref.header.get_zooms()[:3])/1000),'infarct_in_brain':float((truth&(arrays['brain']>0.5)).sum()/truth.sum())if truth.any()else 1.0}));written.append(q);return written
def _arm(plan,sel):
 arms={f['arm']for f in plan['fits']if f[K_PI]==sel['id']};need(arms=={K_AM},'Unreleased preprocessing arm');return K_AM
def scoring_payload(props):
 payload=props.get('item4',{});need(payload.get('schema')=='item4-private-scoring/v1','E066')
 need(set(payload['cache_descriptor'])=={'path','sha256','bytes'},'E067');qc=payload['qc']
 need(qc['source_cache_dice']>=.999 and 400<=qc['brain_ml']<=2500,'E068')
 need(all(math.isfinite(x['prepared_sd'])and x['prepared_sd']>=1e-6 for x in qc['channels'].values()),'E069')
 return payload
def _validate_prep(out,ctx):
 plan,rt,sel=bound_plan(ctx,True);_load_science();arm=_arm(plan,sel);splits=load_frozen_partitions(ctx);cases=sorted((c for s in splits for c in s['val']));files=verify_files(out,ctx.get('completed_steps',{}));root=Path(out).resolve();need(set(ctx['completed_steps'])=={'shared'}|{'native-'+c for c in cases},'E071');need(len(files)==300 and set(files)=={p.relative_to(root).as_posix()for p in root.rglob('*')if p.is_file()},'E072');_,pre=prep_paths(root,arm);need((pre/K_SFJ).read_bytes()==jsonb(splits),'E073');meta=json.loads((pre/K_DJ).read_bytes())['item4'];need(meta=={'arm':arm,K_PI:sel['id'],K_ICS:sel[K_ICS],K_SCS:sel[K_SCS],K_SS:sel[K_SS]},'E074');from nnunetv2.utilities.plans_handling.plans_handler import PlansManager;from nnunetv2.training.dataloading.nnunet_dataset import infer_dataset_class;pm=PlansManager(str(pre/(sel[K_PN]+'.json')));cfg=pm.get_configuration(K_3F);need(list(cfg.normalization_schemes)==[K_N]*len(channels_for(arm)),'E075');folder=pre/cfg.data_identifier;dataset=infer_dataset_class(str(folder))(str(folder));need(len(dataset.identifiers)==len(cases)and set(dataset.identifiers)==set(cases),'E076')
 for case in cases:
  loaded=dataset.load_case(case);data=np.asarray(loaded[0][:]);seg=np.asarray(loaded[1][:]);props=loaded[-1];need(data.ndim==4 and data.shape[0]==len(channels_for(arm)),'E087');need(seg.shape[1:]==data.shape[1:]and np.isfinite(data).all()and np.isfinite(seg).all(),'E088');need(np.isin(seg,[-1,0,1]).all()and'class_locations'in props,'E089');scoring_payload(props)
 meta={K_PS:file_info(pre/(sel[K_PN]+'.json'))['sha256']};return dict(status='PASS',module_sha256=file_hash(__file__),plans_sha256=meta[K_PS],split_sha256=SPLIT_SHA256,files=files,n_cases=99)
def timing_record(fit_id,rows_out,comparison):
 need(len(rows_out)==250 and [r['epoch']for r in rows_out]==list(range(250)),'Incomplete epoch history')
 for r in rows_out:
  need(r[K_TI]==250 and r[K_VI]==50 and math.isfinite(r['elapsed'])and r['elapsed']>0 and 0<=r[K_LW]<=r['elapsed'],'Invalid timing')
 return dict(fit_id=fit_id,completed_epochs=250,elapsed_training_seconds=sum(r['elapsed']for r in rows_out),real_epoch=True,epoch_records=rows_out)
def _trainer_class():
 from nnunetv2.training.nnUNetTrainer.nnUNetTrainer import nnUNetTrainer
 class TimedIterator:
  def __init__(s,inner,owner):
   s.inner=inner;s.owner=owner
  def __iter__(s):return s
  def __next__(s):
   t=time.perf_counter();value=next(s.inner);s.owner._loader_wait+=time.perf_counter()-t;return value
  def __getattr__(s,k):return getattr(s.inner,k)
 class ReviewedTrainer(nnUNetTrainer):
  def __init__(s,plans,configuration,fold,dataset_json,device):
   original=copy.deepcopy(plans);plans=copy.deepcopy(plans);plans['continue_training']=False;super().__init__(plans,configuration,fold,dataset_json,device);s.my_init_kwargs['plans']=dict(copy.deepcopy(original),continue_training=False);s.num_epochs=EPOCHS;s._measurements=[];s._loader_wait=0.0;s._loaded_epoch=None;s._train_batches=0;s._val_batches=0
  def initialize(s):
   super().initialize()
   if hasattr(s,'_verify_case'):
    s.dataset_class=VerifiedFactory(s.dataset_class,s._verify_case)
  def get_dataloaders(s):
   a,b=super().get_dataloaders();return(TimedIterator(a,s),TimedIterator(b,s))
  def train_step(s,batch):
   s._lease.guard();result=super().train_step(batch);need(np.isfinite(result['loss']).all(),'Nonfinite training loss');s._train_batches+=1;return result
  def validation_step(s,batch):
   s._lease.guard();result=super().validation_step(batch);need(np.isfinite(result['loss']).all(),'Nonfinite validation loss');s._val_batches+=1;return result
  def load_checkpoint(s,ckpt_path):
   need(isinstance(ckpt_path,str),'2.8.1 requires a verified checkpoint filename');super().load_checkpoint(ckpt_path);need(s.current_epoch>=0 and s.optimizer is not None,'E136');need(s.current_epoch==0 or s.optimizer.state_dict()['state'],'E137');s._loaded_epoch=int(s.current_epoch)
  def on_epoch_start(s):
   import torch;s._lease.guard();sync_device(s.device);s._epoch_t=time.perf_counter();s._loader_wait=0.0;s._measured_epoch=int(s.current_epoch);s._train_batches=0;s._val_batches=0;super().on_epoch_start()
  def on_epoch_end(s):
   import torch;sync_device(s.device);core=time.perf_counter()-s._epoch_t;super().on_epoch_end();sync_device(s.device);elapsed=time.perf_counter()-s._epoch_t;need(s._train_batches==250 and s._val_batches==50,'E138');rec={'epoch':s._measured_epoch,'elapsed':elapsed,'core_synchronized_seconds':core,'native_seconds':float(s.logger.get_value('epoch_end_timestamps',step=-1)-s.logger.get_value('epoch_start_timestamps',step=-1)),K_LW:s._loader_wait,K_TI:s._train_batches,K_VI:s._val_batches};s.print_to_log_file('ITEM4_EPOCH '+jsonb(rec).decode().strip(),add_timestamp=False);s._measurements.append(rec)
   if s.current_epoch%5==0 or s.current_epoch==1:s._epoch_checkpoint()
 return ReviewedTrainer
def _score_native(ir,tr,arm,fold,splits,priv):
 raw,pre=prep_paths(ir,arm);plans=tr.plans_manager.plans;need(plans['image_reader_writer']=='SimpleITKIO','E099');rows_out=[];valid=Path(tr.output_folder)/K_V
 for case in splits[fold]['val']:
  segimg=nib.load(str(valid/f'{case}.nii.gz'));seg=np.asanyarray(segimg.dataobj)>0.5
  with np.load(valid/f'{case}.npz',allow_pickle=False)as z:p=np.transpose(z['probabilities'][1].astype(np.float32),(2,1,0))
  need(p.shape==seg.shape and np.isfinite(p).all()and((p>=0)&(p<=1)).all(),'E124');need(dice(p>0.5,seg)>=0.99,'E125');cc=_fit_cache(pre,tr,case,priv);pred=resample_from_to(nib.Nifti1Image(seg.astype(np.uint8),segimg.affine),(cc['shape'],cc['affine']),order=0).get_fdata()>0.5;prob=resample_from_to(nib.Nifti1Image(p,segimg.affine),(cc['shape'],cc['affine']),order=1).get_fdata().astype(np.float32);row=patient_scores(cc,prob[cc['mask']],pred);fp=int((pred&~cc[K_LF]&cc['mask']).sum());tn=int((~pred&~cc[K_LF]&cc['mask']).sum());row['specificity']=tn/(tn+fp)if tn+fp else None;row.update(case=case,fold=fold,shuffle=101);need(all((math.isfinite(row[k])for k in('dice','lesion_f1','abs_vol_err_ml','signed_vol_err_ml'))),'E126');rows_out.append({k:None if isinstance(v,(float,np.floating))and(not math.isfinite(v))else v.item()if isinstance(v,np.generic)else v for k,v in row.items()})
 need(len(rows_out)==len(splits[fold]['val']),'E100');Path(priv,'heldout-scores.json').write_bytes(jsonb(rows_out));metrics={}
 for k in('dice','lesion_f1','abs_vol_err_ml','signed_vol_err_ml','precision','recall','specificity','asd_mm','fm_auroc','fm_avg_precision','lesion_ml_outside_mask'):
  vals=[float(r[k])for r in rows_out if r.get(k)is not None and math.isfinite(r[k])];metrics[k]={'n_defined':len(vals),'mean':sum(vals)/len(vals)if vals else None}
 return{'n_heldout':len(rows_out),'fold':fold,'metrics':metrics,'exploratory':True,'uncertainty':'Development-only; patient intervals omit training variance.'}
class CaseVerifier:
 def __init__(self,root,ctx):
  self.root=Path(root);self.ctx={k:v for k,v in ctx.items()if k!='checkpoint'}
 def __call__(self,case):
  splits=membership_guard(self.ctx)
  need(case in {c for row in splits for c in row['val']},'Case outside development membership')
  verify_files(self.root,{'case':self.ctx['completed_steps']['native-'+case]})
class VerifiedFactory:
 def __init__(self,base,verifier):self.base=base;self.verifier=verifier
 def __getattr__(self,name):
  if name=='base':raise AttributeError(name)
  return getattr(self.base,name)
 def __call__(self,*args,**kwargs):return VerifiedDataset(*args,base=self.base,verifier=self.verifier,**kwargs)
class VerifiedDataset:
 def __init__(self,*args,base,verifier,**kwargs):
  self.inner=base(*args,**kwargs);self.verifier=verifier
 def __getattr__(self,name):
  if name=='inner':raise AttributeError(name)
  return getattr(self.inner,name)
 def __len__(self):return len(self.inner)
 def __getitem__(self,key):
  self.verifier(key);return self.inner[key]
 def load_case(self,identifier):
  self.verifier(identifier);return self.inner.load_case(identifier)
def _fit_payload(pre,tr,case):
 import pickle;tr._verify_case(case);folder=pre/tr.configuration_manager.data_identifier
 with(folder/(case+'.pkl')).open('rb')as f:return scoring_payload(pickle.load(f))
def _fit_cache(pre,tr,case,priv):
 payload=_fit_payload(pre,tr,case);ir=in_place_inputs(tr._verify_case.ctx)
 return load_cache(str(read_verified(ir,payload['cache_descriptor'])),config_hash(FEATURE_CFG),case)
def _fit_truth(pre,tr,cases,work):
 base=Path(work)/'native-inputs';base.mkdir(exist_ok=True);raw=(pre/K_DJ).read_bytes();meta=json.loads(raw);fingerprint=meta['item4_fingerprint'];need(isinstance(fingerprint,dict)and fingerprint,'E101')
 for name,b in[(K_DJ,raw),(K_SFJ,(pre/K_SFJ).read_bytes()),(K_DFJ,jsonb(fingerprint))]:
  p=base/name
  if p.exists():need(p.read_bytes()==b,'E139')
  else:
   put_once(base,name,b)
 tr.preprocessed_dataset_folder_base=str(base);folder=base/'gt_segmentations';folder.mkdir(exist_ok=True)
 for case in cases:
  desc=_fit_payload(pre,tr,case)['truth_descriptor'];b=read_verified(in_place_inputs(tr._verify_case.ctx),desc).read_bytes();p=folder/f'{case}.nii.gz'
  if p.exists():need(p.read_bytes()==b,'E140')
  else:
   put_once(base,p.relative_to(base).as_posix(),b)
 tr.gt_segmentations_folder=str(folder)
def cpu_capacity():
 affinity=len(os.sched_getaffinity(0));p=Path('/sys/fs/cgroup/cpu.max');quota=None
 if p.exists():
  q,period=p.read_text().split();quota=None if q=='max'else int(q)/int(period)
 return {'logical_cpu_count':os.cpu_count(),'affinity_logical_cpus':affinity,
         'quota_cpu_equivalents':quota,'effective_logical_capacity':min(affinity,quota)if quota else affinity}
def sync_device(device):
 import torch
 if device.type=='cuda':torch.cuda.synchronize(device)
 else:
  need(device.type=='cpu','E163')
def membership_guard(ctx):
 splits=load_frozen_partitions(ctx);members={c for row in splits for c in row['val']};need(ctx['colab']['development_manifest']['sha256']==COHORT_SHA256,'development manifest binding');dev=read_meta(ctx,ctx['colab']['development_manifest']);excluded=read_meta(ctx,ctx['colab']['exclusions']);need(len(dev['cases'])==len(set(dev['cases']))==99 and set(dev['cases'])==members,'positive membership failed');need(len(excluded['cases'])==len(set(excluded['cases']))==49 and not members&set(excluded['cases']),'exclusion membership failed');return splits
def file_hash(path):return file_info(path)["sha256"]
def check_trainer_source():
 from importlib.metadata import version;import inspect;from nnunetv2.training.nnUNetTrainer.nnUNetTrainer import nnUNetTrainer
 if version('nnunetv2')!='2.8.1'or file_hash(inspect.getfile(nnUNetTrainer))!=TRAINER_SOURCE_SHA256:raise ValueError('NNUNET_NATIVE_SOURCE_CHANGED')
def readjson(raw):
 def pairs(items):
  out={}
  for key,value in items:
   need(key not in out,'duplicate JSON key');out[key]=value
  return out
 def invalid(value):raise InputError('nonfinite JSON')
 def number(value):
  v=float(value);need(math.isfinite(v),'nonfinite JSON');return v
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=invalid,parse_float=number)
def checked_path(value,missing=False):
 import stat;p=Path(value);need(p.is_absolute()and str(p)==str(value)and'..'not in p.parts,'Invalid absolute path')
 for q in reversed([p,*p.parents]):
  try:s=q.lstat()
  except FileNotFoundError:
   need(missing,'missing path');continue
  need(not stat.S_ISLNK(s.st_mode),'symlink refused');need(stat.S_ISDIR(s.st_mode)or stat.S_ISREG(s.st_mode),'special path refused')
  if stat.S_ISREG(s.st_mode):need(q==p and s.st_nlink==1,'file alias refused')
 return p
def read_meta(ctx,desc):
 need(set(desc)=={'path','sha256','bytes'},'metadata descriptor');p=checked_path(desc['path']);root=checked_path(ctx['colab']['metadata_root']);need(p.is_relative_to(root)and p!=root,'Metadata root mismatch');need(digest(desc['sha256'])and type(desc['bytes'])is int and desc['bytes']>0,'metadata identity');raw=p.read_bytes();need({'sha256':sha_bytes(raw),'bytes':len(raw)}=={k:desc[k]for k in('sha256','bytes')},'metadata mismatch');return readjson(raw)
class DriveInputs:
 def __init__(me,mapping,inv,allowed):
  need(set(mapping)=={'schema','roots','files'}and mapping['schema']=='colab-in-place-inputs/v1','mapping schema');need(isinstance(mapping['files'],list)and mapping['files'],'mapping rows');need(mapping['roots']==allowed and allowed,'authorized roots changed');me.roots={k:checked_path(v)for k,v in allowed.items()};roots=list(me.roots.values());need(len(set(roots))==len(roots)and all(not a.is_relative_to(b)for i,a in enumerate(roots)for j,b in enumerate(roots)if i!=j),'ambiguous roots');me.rows={};me.inventory=inv;paths_seen=set()
  for row in mapping['files']:
   need(set(row)=={'logical_path','root','relative_path','sha256','bytes'},'mapping row schema');logical=row['logical_path'];relative=row['relative_path'];need(logical in inv and logical not in me.rows,'Invalid logical path');need(row['root']in me.roots,'unauthorized root');need(isinstance(relative,str)and relative and not relative.startswith('/')and all(x not in('','.','..')for x in relative.split('/'))and'\\'not in relative,'Invalid relative path');need(type(row['bytes'])is int and{k:row[k]for k in('sha256','bytes')}==inv[logical],'mapping differs from frozen identity');p=me.roots[row['root']]/relative;need(p not in paths_seen,'duplicate physical mapping');paths_seen.add(p);me.rows[logical]=row
  need(set(me.rows)==set(inv),'Incomplete mapping')
 def path(me,logical):
  row=me.rows[logical];root=me.roots[row['root']];p=checked_path(str(root/row['relative_path']),missing=True);need(p.is_relative_to(root)and p!=root,'input outside authorized root');return p
 def verify(me):
  missing=[];seen={};inodes=set()
  for logical in sorted(me.rows):
   if hasattr(me,'contract'):membership_guard(me.contract)
   p=me.path(logical)
   try:s=p.stat()
   except FileNotFoundError:
    missing.append(dict(me.rows[logical]));continue
   import stat;need(stat.S_ISREG(s.st_mode)and s.st_nlink==1,'Input alias or special file');inode=(s.st_dev,s.st_ino);need(inode not in inodes,'physical alias');inodes.add(inode);actual=file_info(p);need(actual==me.inventory[logical],'frozen input mismatch: '+logical);seen[logical]=actual
  return{'schema':'colab-input-check/v1','arm':K_AM,'status':'MISSING'if missing else'VERIFIED','missing':missing,'observed':seen,'ctp_required':False,'discovery_performed':False}
 def read(me,desc):
  if hasattr(me,'contract'):membership_guard(me.contract)
  logical=desc['path'];need(logical in me.rows,'unmapped read');need({k:desc[k]for k in('sha256','bytes')}==me.inventory[logical],'unfrozen read');p=me.path(logical);need(file_info(p)==me.inventory[logical],'input changed at read');return p
def in_place_inputs(ctx):
 splits=membership_guard(ctx);cases=sorted(c for row in splits for c in row['val']);cfg=ctx['colab'];inv=read_meta(ctx,cfg['frozen_inventory']);need(sha_bytes(json.dumps(inv,sort_keys=True,allow_nan=False).encode())==BASE_INPUT_SHA256,'frozen inventory mismatch');required={p for c in cases for p in dict(source_paths(c,False),cache=f'feature-cache-2mm-v2/{c}.npz').values()}|{K_BPJ,K_BHJ};need(set(inv)==required and len(required)==893,'released-arm inventory mismatch')
 for item in inv.values():need(set(item)=={'sha256','bytes'}and digest(item['sha256'])and type(item['bytes'])is int and item['bytes']>0,'frozen file identity')
 mapping=read_meta(ctx,cfg['input_mapping']);excluded=read_meta(ctx,cfg['exclusions'])['cases'];need(all(not any(x in str(mapping['roots'][row['root']])+'/'+row['relative_path']for x in excluded)for row in mapping['files']),'excluded identifier in physical mapping');result=DriveInputs(mapping,inv,cfg['authorized_input_roots']);result.contract=ctx;return result
def actual_environment():
 import sys,platform,subprocess,importlib.metadata as md,torch;packages={d.metadata['Name']:d.version for d in md.distributions()if d.metadata['Name']};need(sys.version_info[:2]==(3,13)and all(md.version(k)==v for k,v in ADDED_PACKAGES.items()),'Runtime/package mismatch');ram=os.sysconf('SC_PAGE_SIZE')*os.sysconf('SC_PHYS_PAGES');capacity=cpu_capacity();need(capacity['effective_logical_capacity']>=2 and ram>=16*1024**3,'insufficient observed CPU/RAM');need(torch.cuda.is_available()and'A100'in torch.cuda.get_device_name(0),'A100 required');gpu=torch.cuda.get_device_properties(0);need(gpu.total_memory>=39*1024**3,'A100 memory');driver=command(['nvidia-smi','--id=0','--query-gpu=driver_version,name,memory.total','--format=csv,noheader'],timeout=10).stdout.strip();return{'schema':'colab-environment-observation/v1','unix':time.time(),'python':sys.version,'platform':platform.platform(),'packages':packages,'torch_cuda':torch.version.cuda,'cudnn':torch.backends.cudnn.version(),'gpu':torch.cuda.get_device_name(0),'gpu_bytes':gpu.total_memory,'driver':driver,'cpu':capacity,'ram_bytes':ram,'augmentation_workers_requested':2,'module_sha256':file_info(__file__)['sha256'],'torch_imported':torch.__version__,'numpy_imported':np.__version__,'torch_file':torch.__file__}
EPOCHS=250;SEED=101;WORKERS=2;PLANS_NAME='nnUNetResEncUNetMPlans';METADATA_ROOT='/content/drive/MyDrive/isles-pilot/colab-1ad5fafc220b3d65f576ce08/package';RESULTS_ROOT='/content/drive/MyDrive/isles-pilot/colab-arm-b9d64a3c09b799bc10b0eba7-PRIVATE';PNORM_V2_LOCKS={'0': 'DRIVE-ID-REDACTED-015', '1': 'DRIVE-ID-REDACTED-016', '2': 'DRIVE-ID-REDACTED-017', '3': 'DRIVE-ID-REDACTED-018', '4': 'DRIVE-ID-REDACTED-019'};INPUT_REFERENCE_DRIVE_FILE_ID='DRIVE-ID-REDACTED-020';INPUT_REFERENCE_SHA256='61f1165e9be349e93fc2db0ff3dbaf2af282c743f07b74ab1dcd0b6cf5f0cc9b'
ADDED_PACKAGES={'nnunetv2':'2.8.1','numpy':'2.2.6','pandas':'2.2.3','scipy':'1.15.3',
 'nibabel':'5.4.2','scikit-learn':'1.6.1','SimpleITK':'2.5.2','dynamic-network-architectures':'0.4.4'}
def private_output_root():
 import google.auth
 from google.auth.transport.requests import AuthorizedSession
 credentials,_=google.auth.default();url='https://www.googleapis.com/drive/v2/files'
 with AuthorizedSession(credentials)as session:
  parent='root'
  for name in ('isles-pilot',Path(RESULTS_ROOT).name):
   r=session.get(url,params={'q':"'%s' in parents and title = '%s' and trashed = false"%(parent,name)},timeout=30);r.raise_for_status();items=r.json().get('items',[])
   if not items and name==Path(RESULTS_ROOT).name:
    r=session.post(url,json={'title':name,'mimeType':'application/vnd.google-apps.folder','parents':[{'id':parent}]},timeout=30);r.raise_for_status();items=[r.json()]
   need(len(items)==1 and items[0]['mimeType']=='application/vnd.google-apps.folder','Ambiguous private folder')
   parent=items[0]['id'];r=session.get(url+'/'+parent+'/permissions',timeout=30);r.raise_for_status();ps=r.json().get('items',[])
   need(len(ps)==1 and ps[0].get('role')=='owner'and ps[0].get('type')=='user','Results parent must be owner-only')
def delivery_check(arm,folds):
 need(arm==K_AM and type(folds)is tuple and folds==(0,1,2,3,4)and all(type(f)is int for f in folds),'Require folds 0-4');return folds
def stream_command(args):
 import subprocess
 p=subprocess.Popen(args,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,bufsize=1)
 for line in p.stdout:print(line,end='',flush=True)
 need(p.wait()==0,'Subprocess failed; see output')
def command(args, **kwargs):
 import subprocess
 result=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,**kwargs)
 if result.stdout:print(result.stdout,flush=True)
 if result.stderr:print(result.stderr,flush=True)
 if result.returncode:raise RuntimeError('Subprocess failed with exit '+str(result.returncode))
 return result
def install_dependencies():
 import sys,importlib.metadata as md
 need(sys.version_info[:2]==(3,13),'Default Colab Python 3.13 required')
 existing={k:md.version(k)for k in ('torch','torchvision','torchaudio')if importlib.util.find_spec(k)}
 need('torch'in existing,'Preinstalled Colab torch required')
 constraints=Path('/content/pnorm-v2-preinstalled-constraints.txt')
 constraints.write_text(''.join(k+'=='+v+'\n'for k,v in existing.items()))
 with tempfile.TemporaryDirectory(prefix='pnorm-v2-wheel-')as d:
  command([sys.executable,'-m','pip','download','--no-deps','--only-binary=:all:','-d',d,'nnunetv2==2.8.1'])
  wheel=next(Path(d).glob('*.whl'));need(file_hash(wheel)==WHEEL_SHA256,'Wheel mismatch')
  command([sys.executable,'-m','pip','install','--disable-pip-version-check','--report','/content/install-report.json','-c',str(constraints),str(wheel),*[k+'=='+v for k,v in ADDED_PACKAGES.items()if k!='nnunetv2']])
 need(all(md.version(k)==v for k,v in existing.items()),'Torch changed')
def compatible_env(env):
 import sys,importlib.metadata as md
 return{'python':list(sys.version_info[:2]),
 'packages':{k:md.version(k)for k in(*ADDED_PACKAGES,'torch','dynamic-network-architectures',
 'batchgenerators','batchgeneratorsv2','blosc2')},
 'cuda':env['torch_cuda'],'cudnn':env['cudnn'],'gpu_family':'A100',
 'native_trainer_sha256':TRAINER_SOURCE_SHA256,'compile':True}
def reference_bytes():
 import google.auth;from google.auth.transport.requests import AuthorizedSession;credentials,_=google.auth.default()
 with AuthorizedSession(credentials)as session:
  r=session.get('https://www.googleapis.com/drive/v3/files/'+INPUT_REFERENCE_DRIVE_FILE_ID,
 params={'alt':'media'},timeout=30)
  r.raise_for_status();return r.content
def parse_input_reference(raw):
 need(sha_bytes(raw)==INPUT_REFERENCE_SHA256,'Input reference changed')
 ref=readjson(raw);need(ref['schema']=='colab-accepted-input-reference/v1'and ref['colab']['metadata_root']==METADATA_ROOT,'Reference schema/root')
 need(ref['fit_lock_ids']==PNORM_V2_LOCKS,'Arm lock binding');return ref
def load_input_reference():
 ref=parse_input_reference(reference_bytes());need(ref['fit_lock_ids']==PNORM_V2_LOCKS,'Pnorm v2 lock binding changed');membership_guard(ref);return ref
def fit_config(fold):
 return{'arm':K_AM,'fold':fold,'seed':SEED,'epochs':EPOCHS,'lr_horizon':250,
 'training_iterations':250,'validation_iterations':50,'workers':WORKERS,
 'fingerprint_workers':2,'checkpoint_every_epochs':5,'windows':{k:list(WINDOWS[k])for k in channels_for(K_AM)},'channels':list(channels_for(K_AM)),
 'configuration':K_3F,'plans_name':PLANS_NAME,'normalization':[K_N]*6,'patient_normalization':dict(PNORM_NN,channels=list(PERF_KINDS)),
 'baseline_plans_sha256':BASE_PLANS_SHA256,'input_inventory_sha256':BASE_INPUT_SHA256,
 'cohort_sha256':COHORT_SHA256,'split_sha256':SPLIT_SHA256,
 'source_capture_sha256':'b252b308815e983df2d9d86975a6d590e20d2600ea2f118696263797e8509f5c'}
def make_contract(ref,fold,env,att):
 cfg=fit_config(fold)
 sel={'id':'prep-A1_pnorm_v2',K_PN:PLANS_NAME,K_ICS:BASE_INPUT_SHA256,K_CS:COHORT_SHA256,
 K_SS:SPLIT_SHA256,K_SCS:cfg['source_capture_sha256']}
 c={'frozen_partitions':ref['frozen_partitions'],'colab':ref['colab'],
 K_EP:{'fits':[{'arm':K_AM,'fold':fold,K_PI:sel['id']}],K_P:[sel]},
 K_P:{K_ES:sha_bytes(jsonb(env))},'attempt_root':str(att),
 'runtime':{'run_id':RUN_ID,'spec_sha256':sha_bytes(jsonb(cfg)),
 'execution':{K_MS:file_info(__file__)['sha256']}}}
 return c
def bound_plan(ctx,preprocessing=False):
 plan=ctx[K_EP];rt=ctx['runtime'];sel=plan[K_P][0]
 need(sel[K_ICS]==BASE_INPUT_SHA256 and sel[K_CS]==COHORT_SHA256 and sel[K_SS]==SPLIT_SHA256,
 'Scientific input binding changed')
 need(rt['execution'][K_MS]==file_info(__file__)['sha256'],'Module identity changed');return plan,rt,sel
def recover_uncommitted(root,known,att):
 import shutil;unknown=[p for p in root.rglob('*')if p.is_file()and p.relative_to(root).as_posix()not in known]
 if unknown:
  archive=Path(att)/'uncommitted'/uuid.uuid4().hex
  for p in unknown:
   dest=archive/p.relative_to(root);dest.parent.mkdir(parents=True,exist_ok=True);shutil.move(str(p),dest)
def preprocess(input_root,output_root,contract):
 import pickle
 from nnunetv2.experiment_planning.dataset_fingerprint.fingerprint_extractor import DatasetFingerprintExtractor
 from nnunetv2.utilities.plans_handling.plans_handler import PlansManager
 ctx=contract;need(str(input_root)==METADATA_ROOT,'Input root changed');_load_science()
 _,_,sel=bound_plan(ctx,True);splits=membership_guard(ctx);ir=in_place_inputs(ctx)
 manifest=input_manifest(ir,ctx,sel);root=Path(output_root);root.mkdir(parents=True,exist_ok=True)
 done=ctx.setdefault('completed_steps',{});recover_uncommitted(root,verify_files(root,done),ctx['attempt_root'])
 cases=sorted(manifest['cases']);need(set(done)<={'shared'}|{'native-'+c for c in cases},'Unknown preparation steps')
 _,dest=prep_paths(root,K_AM)
 with tempfile.TemporaryDirectory(prefix='pnorm-v2-',dir='/content')as td:
  stage=Path(td);_native_paths(stage/'raw',stage/'preprocessed',stage/'results');raw,pre=prep_paths(stage,K_AM)
  pending=[c for c in cases if 'native-'+c not in done]
  for c in (cases if 'shared'not in done else pending):_case_raw(ir,stage,ctx,c,manifest['cases'][c],K_AM)
  if 'shared'not in done:
   dataset={'channel_names':{str(i):'noNorm'for i in range(6)},'labels':{'background':0,'infarct':1},'numTraining':99,'file_ending':'.nii.gz'}
   put_once(stage,(raw/K_DJ).relative_to(stage).as_posix(),jsonb(dataset))
   DatasetFingerprintExtractor(raw.name,num_processes=2,verbose=False).run(overwrite_existing=False)
   plans=readjson(read_verified(ir,manifest['baseline_plans']).read_bytes())
   handoff=readjson(read_verified(ir,manifest[K_BH]).read_bytes())
   need(plans==handoff['plans']and all(handoff['windows'][k]==list(WINDOWS[k])for k in BASE6),'Baseline plans/windows mismatch')
   plans=copy.deepcopy(plans);plans['dataset_name']=raw.name
   for cfg in plans[K_C].values():
    if K_NS in cfg:need(cfg[K_NS]==[K_N]*6,'Frozen normalization changed')
   fingerprint=readjson((pre/K_DFJ).read_bytes())
   if K_FIPPC in plans:plans[K_FIPPC]=fingerprint[K_FIPPC]
   dataset.update(item4_fingerprint=fingerprint,item4={'arm':K_AM,K_PI:sel['id'],K_ICS:sel[K_ICS],K_SCS:sel[K_SCS],K_SS:sel[K_SS]})
   files=[]
   for name,value in ((K_DJ,dataset),(sel[K_PN]+'.json',plans),(K_SFJ,splits)):
    rel=(dest/name).relative_to(root).as_posix();put_once(root,rel,jsonb(value));files.append(rel)
   commit_step(root,ctx,'shared',files)
  pre.mkdir(parents=True,exist_ok=True)
  for name in (K_DJ,sel[K_PN]+'.json'):(pre/name).write_bytes((dest/name).read_bytes())
  pm=PlansManager(str(pre/(sel[K_PN]+'.json')));cfg=pm.get_configuration(K_3F);worker=cfg.preprocessor_class(verbose=False);folder=pre/cfg.data_identifier;folder.mkdir(exist_ok=True)
  for c in pending:
   worker.run_case_save(str(folder/c),[str(raw/'imagesTr'/f'{c}_{i:04d}.nii.gz')for i in range(6)],str(raw/'labelsTr'/f'{c}.nii.gz'),pm,cfg,readjson((pre/K_DJ).read_bytes()))
   prop=folder/(c+'.pkl')
   with prop.open('rb')as f:props=pickle.load(f)
   props['item4']={'schema':'item4-private-scoring/v1','cache_descriptor':manifest['cases'][c]['cache'],'truth_descriptor':manifest['cases'][c]['lesion'],'qc':readjson((stage/'qc'/f'{c}.json').read_bytes())}
   with prop.open('wb')as f:pickle.dump(props,f,protocol=4)
   emitted=list(folder.glob(c+'.*'))+list(folder.glob(c+'_seg.*'));need(len(emitted)==3,'Native case file contract changed');files=[]
   for q in emitted:
    rel=q.relative_to(stage).as_posix();put_once(root,rel,q.read_bytes());files.append(rel)
   commit_step(root,ctx,'native-'+c,files)
 return validate_preprocessing(root,ctx)
def validate_preprocessing(output_root,contract):
 out=output_root;ctx=contract;membership_guard(ctx);return _validate_prep(out,ctx)
class DriveCAS:
 def __init__(me,file_id):
  import google.auth;from google.auth.transport.requests import AuthorizedSession;import re;need(isinstance(file_id,str)and re.fullmatch(r'[A-Za-z0-9_-]+',file_id),'Invalid lock file ID');credentials,_=google.auth.default();me.session=AuthorizedSession(credentials);me.url='https://www.googleapis.com/drive/v2/files/'+file_id
 def read(me):
  perms=me.session.get(me.url+'/permissions',timeout=30);perms.raise_for_status();items=perms.json().get('items',[]);need(len(items)==1 and items[0].get('role')=='owner' and items[0].get('type')=='user','Lock sharing refused')
  from email.utils import parsedate_to_datetime;r=me.session.get(me.url,timeout=30);r.raise_for_status();obj=r.json();need(obj.get('etag')and r.headers.get('Date'),'Drive server version/time missing');need(obj.get('labels',{}).get('trashed')is False and obj.get('mimeType')!='application/vnd.google-apps.shortcut','Invalid lock object');return obj['etag'],parsedate_to_datetime(r.headers['Date']).timestamp(),readjson(obj.get('description')or '{}')
 def replace(me,etag,value):
  r=me.session.patch(me.url,headers={'If-Match':etag},json={'description':jsonb(value).decode()},timeout=30)
  if r.status_code==412:raise InputError('Writer collision')
  r.raise_for_status()
class FitLease:
 def __init__(me,backend,bind):
  import threading;me.backend=backend;me.binding=bind;me.owner=uuid.uuid4().hex;me.mutex=threading.RLock();me.stop=threading.Event();me.error=None;me.thread=None;me.state=None;me.deadline=0
 def acquire(me):
  with me.mutex:
   etag,now,state=me.backend.read();need(not state or state.get('binding')==me.binding,'Fit binding mismatch');need(not state.get('owner')or state.get('expires',0)<=now,'This fit is running in another session')
   if not state:state={'binding':me.binding,'generation':0,'checkpoints':{}}
   state=dict(state,owner=me.owner,expires=now+300,generation=state['generation']+1);me.backend.replace(etag,state);me.state=state;me.deadline=time.monotonic()+240;me.guard()
  return me
 def _update(me,changes=None,release=False):
  with me.mutex:
   etag,now,state=me.backend.read()
   need(state.get('binding')==me.binding and state.get('owner')==me.owner and
 state.get('generation')==me.state['generation']and state.get('expires',0)>now,'Lease lost')
   state.update(changes or{});state['expires']=now+300
   if release:state.update(owner=None,expires=0)
   me.backend.replace(etag,state);me.state=state;me.deadline=time.monotonic()+240
 def guard(me):
  if me.error:raise InputError('Heartbeat failed')from me.error
  need(me.state is not None and me.state.get('owner')==me.owner,'Writer lease required');need(time.monotonic()<me.deadline,'Lease renewal deadline passed')
 def publish(me,key,value):
  me.guard();me._update({key:value})
 def heartbeat(me):
  import threading
  def loop():
   while not me.stop.wait(45):
    try:me._update()
    except BaseException as e:me.error=e;return
  me.thread=threading.Thread(target=loop,daemon=True);me.thread.start()
 def close(me):
  me.stop.set()
  if me.thread:me.thread.join(timeout=35)
  if me.error is None:
   try:me._update(release=True)
   except Exception:pass
def save_record(root,path,obj):
 data=jsonb(obj);put_once(root,path,data);return dict(path=path,**file_info(Path(root)/path))
def read_record(root,ref):
 p=read_verified(root,ref);return readjson(p.read_bytes())
class Checkpoints:
 def __init__(me,root,att,lease):
  me.root=Path(root);me.attempt=Path(att);me.lease=lease
 def publish(me,key,write,meta):
  me.lease.guard();need(key in('latest','best','final'),'Checkpoint key');p=me.attempt/'checkpoints'/(uuid.uuid4().hex+'.pth');p.parent.mkdir(exist_ok=True);start=time.perf_counter();write(p)
  with p.open('rb')as f:os.fsync(f.fileno())
  info=file_info(p)
  rec=dict(info,path=p.relative_to(me.root).as_posix(),metadata=meta,binding=me.lease.binding,
 owner=me.lease.owner,generation=me.lease.state['generation'],write_seconds=time.perf_counter()-start)
  side=save_record(me.root,rec['path']+'.json',rec);need(file_info(p)==info,'Checkpoint readback failed')
  with me.lease.mutex:
   me.lease._update();checkpoints=dict(me.lease.state['checkpoints']);checkpoints[key]=side;me.lease.publish('checkpoints',checkpoints)
  return rec
 def select(me,key):
  me.lease.guard();rec=read_record(me.root,me.lease.state['checkpoints'][key]);need(rec['binding']==me.lease.binding,'Checkpoint mismatch');p=read_verified(me.root,{k:rec[k]for k in('path','sha256','bytes')});need(rec['metadata']['total_epochs']==EPOCHS and 0<=rec['metadata']['next_epoch']<=EPOCHS,'Checkpoint epoch mismatch')
  if key=='final':need(rec['metadata']['next_epoch']==EPOCHS,'Incomplete final checkpoint')
  return p,rec
def resume_choice(checkpoints):return 'final' if 'final' in checkpoints else 'latest' if 'latest' in checkpoints else None
def run_fit(trainer,progress):
 check_trainer_source();progress.lease.guard();need(trainer.num_epochs==EPOCHS and not trainer.is_ddp and not trainer.disable_checkpointing,'250 epochs, single GPU required');trainer.save_every=5;native_save_method=trainer.save_checkpoint
 def publish(key,next_epoch):
  import random,torch;state_epoch=trainer.current_epoch;need(type(next_epoch)is int and 0<=next_epoch<=EPOCHS,'Invalid next epoch')
  def write(path):
   trainer.current_epoch=next_epoch-1
   try:native_save_method(str(path))
   finally:trainer.current_epoch=state_epoch
   blob=torch.load(str(path),map_location='cpu',weights_only=False);need(blob['current_epoch']==next_epoch,'Native epoch mismatch')
   blob['delivery_state']={'python_rng':random.getstate(),'numpy_rng':np.random.get_state(),
 'torch_rng':torch.get_rng_state(),'cuda_rng':torch.cuda.get_rng_state_all(),
 'measurements':copy.deepcopy(trainer._measurements)}
   torch.save(blob,str(path))
  return progress.publish(key,write,{'next_epoch':next_epoch,'total_epochs':EPOCHS,'native_version':'2.8.1'})
 def native_save(me,filename):
  name=Path(filename).name
  if name=='checkpoint_latest.pth':return None
  kinds={'checkpoint_best.pth':'best','checkpoint_final.pth':'final'};need(name in kinds,'Unexpected native checkpoint');return publish(kinds[name],me.current_epoch+1)
 trainer.save_checkpoint=types.MethodType(native_save,trainer);trainer._epoch_checkpoint=lambda:publish('latest',trainer.current_epoch);trainer._lease=progress.lease;choice=resume_choice(progress.lease.state['checkpoints'])
 try:
  if choice:
   import torch,random;path,rec=progress.select(choice);blob=torch.load(str(path),map_location='cpu',weights_only=False);trainer.load_checkpoint(str(path));need(trainer.current_epoch==rec['metadata']['next_epoch'],'Loaded optimizer epoch mismatch');saved=blob['delivery_state'];trainer._measurements=saved['measurements'];need([x['epoch']for x in trainer._measurements]==list(range(trainer.current_epoch)),'Checkpoint history mismatch');random.setstate(saved['python_rng']);np.random.set_state(saved['numpy_rng']);torch.set_rng_state(saved['torch_rng']);torch.cuda.set_rng_state_all(saved['cuda_rng'])
  else:
   trainer.initialize();publish('latest',0)
  resumed=int(trainer.current_epoch)
  if choice!='final':trainer.run_training()
  _,final=progress.select('final');need(trainer.current_epoch==EPOCHS and len(trainer._measurements)==EPOCHS,'Full training incomplete');progress.lease.guard();trainer.perform_actual_validation(save_probabilities=True);return{'resumed_from_epoch':resumed,'final_checkpoint':final,'bitwise_replay_claimed':False,'first_epoch_smoke':'actual full-run epoch 0'}
 finally:
  trainer.save_checkpoint=native_save_method
  for loader in (trainer.dataloader_train,trainer.dataloader_val):
   inner=getattr(loader,'inner',loader)
   if hasattr(inner,'_finish'):inner._finish()
def completed_fit(root,lease):
 ref=lease.state.get('completed')
 if ref is None:return None
 summary=read_record(root,ref);need(summary['binding']==lease.binding and summary['epochs']==EPOCHS and summary['status']=='COMPLETE','Completed fit binding changed');verify_files(root,{'complete':summary['files']});return summary
def execute_fold(ref,fold,env,compat,armlease):
 import random,torch;root=Path(RESULTS_ROOT)/K_AM/f'fold{fold}';checked_path(str(root),missing=True)
 for r in[METADATA_ROOT,*ref['colab']['authorized_input_roots'].values()]:
  r=checked_path(r);need(not root.is_relative_to(r)and not r.is_relative_to(root),'Output/input overlap')
 bind={'module_sha256':file_info(__file__)['sha256'],'input_reference_sha256':INPUT_REFERENCE_SHA256,
 'scientific_config':fit_config(fold),'compatible_environment':compat}
 armroot=Path(RESULTS_ROOT)/K_AM/'fold0';lease=armlease if fold==0 else FitLease(DriveCAS(ref['fit_lock_ids'][str(fold)]),bind).acquire()
 if fold!=0:lease.heartbeat()
 root.mkdir(parents=True,exist_ok=True);att=root/'attempts'/lease.owner;att.mkdir(parents=True,exist_ok=False);started=time.perf_counter();status='FAILED'
 try:
  save_record(root,(att/'start.json').relative_to(root).as_posix(),
 {'binding':bind,'environment':env,'started_unix':time.time(),'generation':lease.state['generation']})
  put_once(att,'execution.py',Path(__file__).read_bytes())
  if Path('/content/install-report.json').exists():put_once(att,'install-report.json',Path('/content/install-report.json').read_bytes())
  put_once(att,'executed-notebook.ipynb',Path('/content/delivery-executed.ipynb').read_bytes());c=make_contract(ref,fold,compat,att);membership_guard(c)
  done=completed_fit(root,lease)
  if done is not None:
   Checkpoints(root,att,lease).select('final');status='VERIFIED_SKIP';return done
  prep_start=time.perf_counter();prep_rec=read_record(armroot,armlease.state['prepared']);need(prep_rec['binding']==armlease.binding,'Preprocessing binding mismatch');prep=rooted(armroot,prep_rec['path']);c['completed_steps']=prep_rec['steps'];validate_preprocessing(prep,c);prep_seconds=time.perf_counter()-prep_start;lease.guard();random.seed(SEED);np.random.seed(SEED);torch.manual_seed(SEED);torch.cuda.manual_seed_all(SEED);os.environ['COLAB_DA_WORKERS']=str(WORKERS);raw,pre=prep_paths(prep,K_AM);work=att/'work';work.mkdir();_native_paths(Path(prep)/'raw',Path(prep)/'preprocessed',work/'native-results');plans=readjson((pre/(PLANS_NAME+'.json')).read_bytes());tr=_trainer_class()(plans,K_3F,fold,readjson((pre/K_DJ).read_bytes()),device=torch.device('cuda',0));Path(tr.output_folder).mkdir(parents=True,exist_ok=True);tr.log_file=str(work/'training.log');tr.num_epochs=EPOCHS;need(tr.num_iterations_per_epoch==250 and tr.num_val_iterations_per_epoch==50,'Iteration counts changed');splits=membership_guard(c);tr._verify_case=CaseVerifier(prep,c);_fit_truth(pre,tr,splits[fold]['val'],work);progress=Checkpoints(root,att,lease);native_start=time.perf_counter();proof=run_fit(tr,progress);losses=[tr.logger.get_value('train_losses',step=i)for i in range(EPOCHS)];need(len(losses)==EPOCHS and all(math.isfinite(float(x))for x in losses),'Nonfinite/incomplete training losses');timing=timing_record(f'A1_pnorm_v2-f{fold}',tr._measurements,'full99-250epochs-native-v1');timing.update(preprocessing_seconds=prep_seconds,native_training_and_validation_seconds=time.perf_counter()-native_start);score_start=time.perf_counter();metrics=_score_native(prep,tr,K_AM,fold,splits,work);timing['scoring_seconds']=time.perf_counter()-score_start;put_once(att,'metrics.json',jsonb(metrics));put_once(att,'timing.json',jsonb(timing));put_once(att,'checkpoint-provenance.json',jsonb(proof));files={p.relative_to(root).as_posix():file_info(p)for p in att.rglob('*')if p.is_file()};put_once(att,'arm-preprocessing-reference.json',jsonb(armlease.state['prepared']));files[(att/'arm-preprocessing-reference.json').relative_to(root).as_posix()]=file_info(att/'arm-preprocessing-reference.json');final=proof['final_checkpoint'];files[final['path']]={k:final[k]for k in('sha256','bytes')}
  summary={'schema':'colab-full250-summary/v1','run_id':RUN_ID,'arm':K_AM,'fold':fold,'epochs':EPOCHS,
 'status':'COMPLETE','binding':bind,'files':files,'metrics':metrics,'wall_seconds':time.perf_counter()-started,
 'public_export':False,'scientific_acceptance':False,'checkpoint_provenance':proof,
 'limitations':'Development-only; one realization; non-bitwise resume.'}
  summary_ref=save_record(root,(att/'run-summary.json').relative_to(root).as_posix(),summary);put_once(att,'run-summary.sha256',(summary_ref['sha256']+'\n').encode());lease.publish('completed',summary_ref);status='COMPLETE';return summary
 finally:
  try:
   import sys,traceback;error=traceback.format_exc()if sys.exc_info()[0]else None;put_once(att,'attempt-end.json',jsonb({'status':status,'wall_seconds':time.perf_counter()-started,'ended_unix':time.time(),'error':error}))
  finally:
   if 'tr'in locals():
    del tr
    import gc;gc.collect();torch.cuda.empty_cache()
   if fold!=0:lease.close()
def main(input_root,output_root,contract):
 ir=input_root;out=output_root;ctx=contract;need(str(ir)==METADATA_ROOT and str(out)==RESULTS_ROOT,'Built-in roots changed');need(isinstance(ctx,dict)and set(ctx)=={'arm','folds'},'Delivery contract fields');delivery_check(ctx['arm'],ctx['folds']);return run_delivery(ctx['arm'],ctx['folds'])
def run_delivery(arm,folds):
 delivery_check(arm,folds);print('Estimate: 14 hours; unmeasured; I/O adds time.',flush=True);os.umask(0o077);os.environ.update(nnUNet_def_n_proc='2',nnUNet_n_proc_DA='2',nnUNet_compile='true');_load_science();check_trainer_source();need(_fx()=={'both_empty':(1.,0),'truth_only':(0.,1),'diagonal_contact_one_piece':(1.,0),'truth_one_pred_two_split':(2/3,1),'one_matched_one_fp':(2/3,1),'iou_0.2_boundary':(1.,0)},'Metric invariants failed');env=actual_environment();compat=compatible_env(env);ref=load_input_reference();private_output_root();import torch;torch.set_num_threads(2);results=[]
 bind={'module_sha256':file_info(__file__)['sha256'],'input_reference_sha256':INPUT_REFERENCE_SHA256,
 'scientific_config':fit_config(0),'compatible_environment':compat}
 armlease=FitLease(DriveCAS(ref['fit_lock_ids']['0']),bind).acquire();armlease.heartbeat()
 try:
  prepare_arm(ref,compat,armlease)
  for fold in folds:results.append(execute_fold(ref,fold,env,compat,armlease))
 finally:armlease.close()
 if set(folds)==set(range(5)):
  rows=[]
  for r in results:
   foldroot=Path(RESULTS_ROOT)/K_AM/f"fold{r['fold']}";matches=[p for p in r['files']if p.endswith('/heldout-scores.json')];need(len(matches)==1,'Heldout score record missing');rows.extend(read_record(foldroot,dict(path=matches[0],**r['files'][matches[0]])))
  validate_full_folds(pd.DataFrame(rows),{k:s['val']for k,s in enumerate(membership_guard(ref))})
 report={'schema':'pnorm-v2-arm-summary/v1','run_id':RUN_ID,'arm':K_AM,'folds':list(folds),'epochs_per_fold':250,
 'n_heldout':len(rows),'mean_dice':float(np.mean([r['dice']for r in rows])),
 'mean_lesion_f1':float(np.mean([r['lesion_f1']for r in rows])),
 'median_abs_volume_error_ml':float(np.median([r['abs_vol_err_ml']for r in rows])),
 'baseline_contrast':'Await baseline inputs; small differences need repeat',
 'public_export':False,'scientific_acceptance':False}
 save_record(Path(RESULTS_ROOT)/K_AM,'arm-summary-'+uuid.uuid4().hex+'.json',report)
 print('All five folds complete; private results saved.');return results
WHEEL_SHA256='58aeb5719c9ee7bdac4b420106940cf3b21ea08a28a494802b0921ca14fde63f'
def prepare_arm(ref,compat,lease):
 root=Path(RESULTS_ROOT)/K_AM/'fold0';checked_path(str(root),missing=True);root.mkdir(parents=True,exist_ok=True);att=root/'preparation-attempts'/lease.owner;att.mkdir(parents=True);c=make_contract(ref,0,compat,att);started=time.perf_counter();status='FAILED'
 try:
  put_once(att,'execution.py',Path(__file__).read_bytes());check=in_place_inputs(c).verify();put_once(att,'inputs.json',jsonb(dict(check,development_count=99,excluded_count=49,membership_checked=True)));need(not check['missing'],'Missing arm inputs');key='prepared'if lease.state.get('prepared')else'preparing';prior=lease.state.get(key);prep_rec=read_record(root,prior)if prior else {'binding':lease.binding,'path':(att/'prepared').relative_to(root).as_posix(),'steps':{}};need(prep_rec['binding']==lease.binding,'Preprocessing mismatch');prep=rooted(root,prep_rec['path']);c['completed_steps']=copy.deepcopy(prep_rec['steps'])
  def save_step(step,files):
   lease.guard();prep_rec['steps'][step]=files;rec=save_record(root,(att/(uuid.uuid4().hex+'.json')).relative_to(root).as_posix(),prep_rec);lease.publish('preparing',rec)
  c['checkpoint']=save_step;valid=validate_preprocessing(prep,c)if key=='prepared'else preprocess(METADATA_ROOT,prep,c);prep_rec['validation']=valid;rec=save_record(root,(att/'preprocessing.json').relative_to(root).as_posix(),prep_rec);lease.publish('prepared',rec);status='VERIFIED'if key=='prepared'else'PREPARED'
 finally:
  put_once(att,'attempt-end.json',jsonb({'status':status,'seconds':time.perf_counter()-started,'error':traceback.format_exc()if status=='FAILED'else None}))
def package_integration(root):
 import shutil
 root=Path(root);dest=root/'evidence-package';dest.mkdir(exist_ok=False)
 allowed=('execution.py','plans.json','console.log','gate.json','evidence.json')
 files={}
 for name in allowed:
  p=root/name
  if not p.exists():continue
  need(p.is_file()and not p.is_symlink()and p.stat().st_size<=8*1024**2,'Compact evidence file bound')
  shutil.copyfile(p,dest/name);need(file_info(p)==file_info(dest/name),'Evidence copy mismatch');files[name]=file_info(p)
 put_once(dest,'manifest.json',jsonb({'schema':'synthetic-evidence-allowlist/v1','arm':K_AM,'files':files,'excluded':'caches, build outputs, checkpoints, images, preprocessed data','scientific_acceptance':False}))
 return files
def synthetic_integration(plans_path,output_root):
 import subprocess,sys,signal
 root=Path(output_root).absolute();need(not root.exists(),'Fresh evidence directory required');root.mkdir(parents=True,mode=0o700)
 put_once(root,'execution.py',Path(__file__).read_bytes())
 p=Path(plans_path);need(file_hash(p)==BASE_PLANS_SHA256,'Bound plans required');put_once(root,'plans.json',p.read_bytes())
 env={k:os.environ[k]for k in('PATH','LD_LIBRARY_PATH','CUDA_VISIBLE_DEVICES')if k in os.environ}
 env.update(TMPDIR=str(root),PYTHONNOUSERSITE='1',nnUNet_compile='true',nnUNet_n_proc_DA='2',nnUNet_def_n_proc='2',OMP_NUM_THREADS='2')
 start=time.perf_counter();status='FAILED';code=None
 with(root/'console.log').open('xb')as log:
  child=subprocess.Popen([sys.executable,str(Path(__file__).resolve()),'--integration-worker',str(root)],env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
  try:code=child.wait(timeout=600);status='PASS'if code==0 else'FAILED'
  except subprocess.TimeoutExpired:os.killpg(child.pid,signal.SIGKILL);child.wait();status='TIMEOUT'
 record=dict(status=status,returncode=code,seconds=time.perf_counter()-start,bound_seconds=600,module_sha256=file_hash(__file__),patient_data=False,files={p.name:file_info(p)for p in root.iterdir()if p.is_file()})
 put_once(root,'gate.json',jsonb(record));print((root/'console.log').read_text(errors='replace'),flush=True)
 try:package_integration(root)
 except Exception:
  put_once(root,'packaging-failure.txt',traceback.format_exc().encode());raise
 need(status=='PASS','Integration failed;retain all evidence');return record
def _integration_worker(root):
 import sys,resource
 def audit(event,args):
  if event in('socket.connect','socket.getaddrinfo'):raise PermissionError('No network')
 sys.addaudithook(audit);need(not Path('/content/drive/MyDrive').exists(),'No Drive mount')
 resource.setrlimit(resource.RLIMIT_CPU,(570,590));resource.setrlimit(resource.RLIMIT_FSIZE,(8*1024**3,8*1024**3))
 r=unittest.TextTestRunner(verbosity=2).run(synthetic_tests());need(r.wasSuccessful()and r.testsRun>0 and not r.skipped,'Pure tests failed')
 _load_science();import torch
 root=Path(root);env=actual_environment();check_trainer_source();torch.set_num_threads(2);torch.cuda.set_per_process_memory_fraction(.85,0);torch.manual_seed(SEED)
 need(file_hash(root/'plans.json')==BASE_PLANS_SHA256,'Plans mismatch');plans=readjson((root/'plans.json').read_bytes());plans['dataset_name']='Dataset734_SYNTHETIC';original=copy.deepcopy(plans);cfg=plans[K_C][K_3F]
 need(cfg[K_NS]==[K_N]*6,'Six-channel plans required');shape=tuple(cfg['patch_size']);batch=cfg['batch_size'];need(math.prod(shape)*batch*6<=100_000_000,'Allocation bound')
 _native_paths(root/'raw',root/'preprocessed',root/'results');folder=root/'preprocessed'/plans['dataset_name']/cfg['data_identifier'];folder.mkdir(parents=True)
 np.savez(folder/'SYNTHETIC_000.npz',data=np.zeros((6,2,2,2),np.float32),seg=np.zeros((1,2,2,2),np.int16))
 dataset={'channel_names':{str(i):'noNorm'for i in range(6)},'labels':{'background':0,'infarct':1},'numTraining':1,'file_ending':'.nii.gz'}
 class Bound:
  def guard(self):need(time.monotonic()<deadline,'Deadline')
 deadline=time.monotonic()+570;tr=_trainer_class()(plans,K_3F,0,dataset,torch.device('cuda',0));tr._lease=Bound();tr.initialize();need(plans==original and tr.num_input_channels==6,'Constructor/arm mismatch')
 rng=np.random.default_rng(42);arrays={k:rng.uniform(.1*WINDOWS[k][1],.8*WINDOWS[k][1],shape).astype(np.float32)for k in BASE6};arrays['brain']=np.ones(shape);x,q=transform_case(arrays,K_AM)
 need(all(q[k]['fallback']=='MAD'for k in PERF_KINDS),'Reference branch absent');data=torch.from_numpy(np.stack(list(x.values()))).unsqueeze(0).repeat(batch,1,1,1,1);target=torch.randint(0,2,(batch,1,*shape))
 targets=[torch.nn.functional.interpolate(target.float(),size=tuple(round(n*s)for n,s in zip(shape,scale)),mode='nearest').long()for scale in tr._get_deep_supervision_scales()]
 before=next(tr.network.parameters()).detach().clone();tr.on_train_epoch_start();loss=tr.train_step({'data':data,'target':targets});sync_device(tr.device);delta=float((next(tr.network.parameters()).detach()-before).abs().max());need(delta>0,'No update')
 tr.logger.log('train_losses',float(loss['loss']),0);tr.save_checkpoint(str(root/'native.pth'))
 blob=torch.load(str(root/'native.pth'),map_location='cpu',weights_only=False)
 need(blob['init_args']['plans']['continue_training'] is False,'Checkpoint flag lost')
 need(blob['current_epoch']==1 and blob['optimizer_state']['state'],'Checkpoint epoch/optimizer absent')
 saved=next(tr.network.parameters()).detach().clone()
 with torch.no_grad():next(tr.network.parameters()).zero_()
 tr.optimizer.state.clear();tr.current_epoch=0
 tr.load_checkpoint(str(root/'native.pth'))
 need(tr.current_epoch==1 and torch.equal(next(tr.network.parameters()),saved),'Reload weights/epoch')
 need(tr.optimizer.state_dict()['state'],'Reload optimizer missing')
 for key,state in tr.optimizer.state_dict()['state'].items():
  for name,value in state.items():
   expected=blob['optimizer_state']['state'][key][name]
   need(torch.equal(value.cpu(),expected)if torch.is_tensor(value)else value==expected,'Optimizer reload mismatch')
 need(tr.grad_scaler.state_dict()==blob['grad_scaler_state'],'Scaler reload mismatch')
 need(float(tr.logger.get_value('train_losses',step=0))==float(loss['loss']),'Logger reload mismatch')
 put_once(root,'evidence.json',jsonb(dict(status='PASS',synthetic_only=True,iterations=1,epochs_completed=0,loss=float(loss['loss']),max_parameter_change=delta,plans_sha256=BASE_PLANS_SHA256,module_sha256=file_hash(__file__),trainer_sha256=TRAINER_SOURCE_SHA256,patch_size=shape,batch_size=batch,channels=list(BASE6),checkpoint_load_exercised=True,environment=env)))
def synthetic_tests():
 from unittest.mock import patch
 class Backend:
  def __init__(self):self.n=0;self.now=1000;self.value={}
  def read(self):return str(self.n),self.now,copy.deepcopy(self.value)
  def replace(self,etag,value):
   need(etag==str(self.n),'CAS conflict');self.n+=1;self.value=copy.deepcopy(value)
 class Tests(unittest.TestCase):
  def setUp(self):
   global np
   import numpy as np
  def test_transform(self):
   shape=(40,40,40);r=np.random.default_rng(19)
   a={k:r.uniform(.1*WINDOWS[k][1],.8*WINDOWS[k][1],shape).astype(np.float32)for k in BASE6};a['brain']=np.ones(shape);a['brain'][0]=0
   for k in PERF_KINDS:a[k][1,0,0]=0
   a['ncct'][1,0,0]=40;a['cbf'][1,0,1]=np.nan;x,q=transform_case(a,K_AM)
   self.assertEqual(tuple(x),BASE6);self.assertGreater(x['ncct'][1,0,0],0);self.assertEqual(x['cbf'][1,0,1],0)
   for k in BASE6:
    self.assertTrue(np.isfinite(x[k]).all());self.assertTrue((x[k][0]==0).all());self.assertFalse(q[k]['coverage_known'])
    if k in PERF_KINDS:self.assertEqual(q[k]['fallback'],'MAD')
    else:np.testing.assert_array_equal(x[k],window01(a[k],*WINDOWS[k])*a['brain'])
    if k in PERF_KINDS:self.assertEqual(x[k][1,0,0],0)
   a['lesion']=r.integers(0,2,shape);y,_=transform_case(a,K_AM)
   for k in BASE6:np.testing.assert_array_equal(x[k],y[k])
   a['cbf'][:]=0
   with self.assertRaisesRegex(InputError,'E034'):transform_case(a,K_AM)
  def test_fallbacks(self):
   v=np.linspace(10,50,30000,dtype=np.float32);b=np.ones(v.shape,bool);levels=[('restricted',~b),('whole',b)]
   x,r=_pnorm_channel(v,'cbf',levels,b);self.assertEqual(r['level'],'whole');self.assertEqual(r['fallback'],'MAD')
   med=np.median(v);scale=1.4826*np.median(abs(v-med));np.testing.assert_allclose(x,(np.clip((v-med)/scale,-5,5)+5)/10,rtol=1e-6)
   v[:]=30;v[:3000]=50;_,r=_pnorm_channel(v,'cbf',levels,b);self.assertEqual(r['fallback'],'SD')
   v[:]=30;x,r=_pnorm_channel(v,'cbf',levels,b);self.assertEqual(r['fallback'],'window');np.testing.assert_allclose(x,30/35)
   _,r=_pnorm_channel(v[:100],'ncct',[('small',b[:100])],b[:100]);self.assertIsNone(r['level'])
  def test_lease_and_corruption(self):
   b=Backend();old=FitLease(b,{'test':True}).acquire()
   with self.assertRaises(InputError):FitLease(b,{'test':True}).acquire()
   b.now+=301;lease=FitLease(b,{'test':True}).acquire()
   with self.assertRaises(InputError):old.publish('bad',1)
   with tempfile.TemporaryDirectory()as d:
    root=Path(d);att=root/'attempt';att.mkdir();cp=Checkpoints(root,att,lease)
    rec=cp.publish('latest',lambda p:p.write_bytes(b'synthetic'),{'next_epoch':5,'total_epochs':250});self.assertEqual(cp.select('latest')[1],rec)
    (root/rec['path']).write_bytes(b'bad')
    with self.assertRaises(InputError):cp.select('latest')
   lease.close()
  def test_membership(self):
   members=[f'SYNTHETIC_{i:03d}'for i in range(99)];parts={f'101_{k}':{'held':members[k::5],'train':[x for x in members if x not in members[k::5]]}for k in range(5)}
   self.assertEqual(len(split_document(parts)),5);parts['101_0']['held'].append(members[0])
   with self.assertRaises(InputError):split_document(parts)
   with self.assertRaises(InputError):parse_input_reference(b'changed')
   self.assertEqual(delivery_check(K_AM,(0,1,2,3,4)),(0,1,2,3,4))
   with self.assertRaises(InputError):delivery_check(K_AM,(0,))
  def test_resume_and_skip(self):
   self.assertIsNone(resume_choice({}));self.assertEqual(resume_choice({'latest':1}),'latest');self.assertEqual(resume_choice({'final':1}),'final')
   lease=FitLease(Backend(),{'arm':K_AM}).acquire()
   self.assertIsNone(completed_fit('.',lease))
   lease.state['completed']={}
   summary={'binding':lease.binding,'epochs':250,'status':'COMPLETE','files':{}}
   with patch(__name__+'.read_record',return_value=summary),patch(__name__+'.verify_files'):
    self.assertEqual(completed_fit('.',lease),summary)
    summary['epochs']=249
    with self.assertRaises(InputError):completed_fit('.',lease)
   lease.close()
  def test_metrics(self):
   self.assertEqual(_fx(),{'both_empty':(1.,0),'truth_only':(0.,1),'diagonal_contact_one_piece':(1.,0),'truth_one_pred_two_split':(2/3,1),'one_matched_one_fp':(2/3,1),'iou_0.2_boundary':(1.,0)})
 return unittest.defaultTestLoader.loadTestsFromTestCase(Tests)
if __name__=='__main__':
 import sys
 if len(sys.argv)==4 and sys.argv[1]=='--synthetic-integration':synthetic_integration(sys.argv[2],sys.argv[3])
 elif len(sys.argv)==3 and sys.argv[1]=='--integration-worker':_integration_worker(sys.argv[2])
 elif len(sys.argv)==2 and sys.argv[1]=='--pure-tests':
  result=unittest.TextTestRunner(verbosity=2).run(synthetic_tests());need(result.wasSuccessful()and result.testsRun>0 and not result.skipped,'Pure tests failed')
 else:
  need(len(sys.argv)==3,'Internal invocation required')
  result=main(METADATA_ROOT,RESULTS_ROOT,{'arm':sys.argv[1],'folds':tuple(int(x)for x in sys.argv[2].split(','))});Path('/content/pnorm-v2-completed.json').write_bytes(jsonb(result))
