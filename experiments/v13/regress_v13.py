from pathlib import Path
import json,sys,time
from cet_spectral import SpectralField,sha,load,moments,TRAIN,VAL,TEST,N,stats
from cet_one_field import test as inherited_test
from cet_discover import scans,score
from cet_nonlinear import test as nonlinear_test
import numpy as np
root=Path(sys.argv[1]);path=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True);t=time.monotonic();h=sha(path);f=SpectralField.load(path);d=json.loads(path.read_text());
a=score(f.prior.inherited.shift,d['encoder'],[x for x in scans(root/'data.zip') if x[1]>=11],d['width'],f,d['ar_baseline']);
b=inherited_test(root,path,out/'inherited_regression.json',field=f)
c=nonlinear_test(root/'hoiDataPublic.rar',path,out/'nonlinear_regression.json',loaded=f)
assert h==sha(path)
(out/'optical_regression.json').write_text(json.dumps({'field_sha256':h,'rank':d['rank'],'heldout':a},indent=2)+'\n')
# compare exact shared spectral identities on predictions across all nine blocks,
# including training contexts; report observed discrepancies separately.
ps={(i,j):f.read(('spectral',i,j,N)) for i in range(3) for j in range(3)}
ms={k:moments(v) for k,v in ps.items()};m0=ms[0,0][0]
err=max(float(np.max(abs(q[0]-m0))) for q in ms.values())
local=max([float(np.max(abs(ms[i,j][1]-ms[i,0][1]))) for i in range(3) for j in range(3)]+[float(np.max(abs(ms[i,j][2]-ms[0,j][2]))) for i in range(3) for j in range(3)])
assert err<1e-12 and local<1e-12
train=load(root/'dataset.zip',TRAIN);fit={str(k):stats(v,ps[k]) for k,v in train.items()};print('training reconstruction errors:',fit)
print('all checks:',b['checks'],'spectral identities',err,local,'runtime',time.monotonic()-t)
(out/'audit.json').write_text(json.dumps(dict(field_sha256=h,common_spectrum_max_error=err,shared_local_marginals_max_error=local,train_reconstruction=fit,elapsed_seconds=time.monotonic()-t),indent=2)+'\n')
