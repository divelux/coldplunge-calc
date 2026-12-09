#!/usr/bin/env python3
"""Hand-built pure-Python wheel (no hatchling on this server). Output: dist/coldplunge_calc-<ver>-py3-none-any.whl"""
import base64, hashlib, os, zipfile
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VER = '1.0.0'; DI = f'coldplunge_calc-{VER}.dist-info/'
readme = open(os.path.join(R, 'README.md'), encoding='utf-8').read()
meta = f"""Metadata-Version: 2.1
Name: coldplunge-calc
Version: {VER}
Summary: Cold plunge math: pounds of ice to cool a tub, tub volume and fill line, chiller electricity cost by U.S. state. No dependencies.
Home-page: https://diveluxwellness.com/tools/ice-bath-ice-calculator/
Author: DIVELUX Inc.
License: MIT
Project-URL: Homepage, https://diveluxwellness.com/tools/ice-bath-ice-calculator/
Project-URL: Source, https://github.com/divelux/coldplunge-calc
Keywords: cold-plunge,ice-bath,chiller,calculator,heat-of-fusion,electricity-cost,eia,wellness
Classifier: Development Status :: 5 - Production/Stable
Classifier: Environment :: Console
Classifier: License :: OSI Approved :: MIT License
Classifier: Operating System :: OS Independent
Classifier: Programming Language :: Python :: 3
Classifier: Topic :: Utilities
Requires-Python: >=3.9
Description-Content-Type: text/markdown

{readme}"""
files = {}
src = os.path.join(R, 'src', 'coldplunge_calc')
for n in sorted(os.listdir(src)):
    if n.endswith(('.py', '.json')):
        files['coldplunge_calc/' + n] = open(os.path.join(src, n), 'rb').read()
files[DI + 'METADATA'] = meta.encode()
files[DI + 'WHEEL'] = b'Wheel-Version: 1.0\nGenerator: divelux-make-wheel 1.0\nRoot-Is-Purelib: true\nTag: py3-none-any\n'
files[DI + 'entry_points.txt'] = b'[console_scripts]\ncoldplunge-calc = coldplunge_calc.__main__:main\n'
files[DI + 'licenses/LICENSE'] = open(os.path.join(R, 'LICENSE'), 'rb').read()
rec = []
for p, b in files.items():
    h = base64.urlsafe_b64encode(hashlib.sha256(b).digest()).rstrip(b'=').decode()
    rec.append(f'{p},sha256={h},{len(b)}')
rec.append(DI + 'RECORD,,')
files[DI + 'RECORD'] = ('\n'.join(rec) + '\n').encode()
os.makedirs(os.path.join(R, 'dist'), exist_ok=True)
fn = os.path.join(R, 'dist', f'coldplunge_calc-{VER}-py3-none-any.whl')
with zipfile.ZipFile(fn, 'w', zipfile.ZIP_DEFLATED) as z:
    for p, b in files.items():
        zi = zipfile.ZipInfo(p, (2026, 12, 9, 0, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED; zi.external_attr = 0o644 << 16
        z.writestr(zi, b)
print(fn, os.path.getsize(fn))
