INPUT = '/content/isles-p001-input-16813698'
AUDIT = '/content/drive/MyDrive/isles-pilot/input-acquisition-16813698'
URL = 'https://zenodo.org/records/16813698/files/train.7z?download=1'
SIZE = 99014629647
MD5 = '36ae28b9a17f7340b8bbef62b595cb57'

import hashlib, json, os, time, urllib.request
from pathlib import Path
root, audit = Path(INPUT), Path(AUDIT)
def status(value):
    p = audit/'status.tmp'
    p.write_text(json.dumps({'status':value}))
    os.replace(p,audit/'status.json')
try:
    status('RUNNING')
    started=time.monotonic(); count=0; digest=hashlib.md5()
    with urllib.request.urlopen(URL, timeout=120) as response, (root/'train.7z.part').open('xb') as output:
        os.chmod(output.name,0o600)
        while True:
            if time.monotonic()-started>14400: raise TimeoutError('four-hour acquisition limit')
            block=response.read(8<<20)
            if not block:break
            count+=len(block)
            if count>SIZE:raise ValueError('archive exceeds pinned size')
            output.write(block);digest.update(block)
    if count!=SIZE or digest.hexdigest()!=MD5:raise ValueError('archive identity mismatch')
    os.replace(root/'train.7z.part',root/'train.7z')
    (audit/'identity.json').write_text(json.dumps({'url':URL,'size_bytes':count,
        'md5':digest.hexdigest(),'wall_seconds':time.monotonic()-started}))
    status('VALIDATED')
except BaseException:
    import traceback
    traceback.print_exc()
    status('FAILED')
    raise
