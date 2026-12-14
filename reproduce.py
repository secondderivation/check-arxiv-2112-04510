# Offline replay of selected calculations on saved numerical evidence.
import json, hashlib, math
from decimal import Decimal
from pathlib import Path

def check(ok, label):
    if not ok:
        raise ValueError(label)

raw = Path(__file__).with_name('values.json').read_bytes()
check(hashlib.sha256(raw).hexdigest() == '003d4c5770189cf279e423eeb7d6093cd71ff6b0b6a88e112458e866920901d3', 'input fingerprint')
data = json.loads(raw)
x, sx = data['5logH0']
h = 10 ** (x/5)
err = math.log(10)*h*sx/5
dof = data['rows'] - data['parameters']
check(dof == 3445, 'degrees of freedom')
check([round(h,2), round(err,2), round(data['chi2']/dof,4)] == [73.04,1.01,1.0313], 'baseline')
print(h, err, data['chi2']/dof)
print('PASS: selected summary calculations')
