"""Re-run inherited tests through the same v12 frozen field."""
from pathlib import Path
import json,sys
from cet_nonlinear import UnifiedField,sha
from cet_discover import scans,score
from cet_one_field import test
root=Path(sys.argv[1]);p=Path(sys.argv[2]);f=UnifiedField.load(p);d=json.loads(p.read_text());h=sha(p)
data=[x for x in scans(root/'data.zip') if x[1]>=11]
x=dict(field_sha256=h,rank=d['rank'],heldout=score(f.inherited.shift,d['encoder'],data,d['width'],f,d['ar_baseline']))
Path('optical_regression.json').write_text(json.dumps(x,indent=2)+'\n')
y=test(root,p,'inherited_regression.json',field=f);assert sha(p)==h
print(json.dumps({'optical':x,'inherited':y},indent=2))
