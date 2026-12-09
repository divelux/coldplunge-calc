"""Compares the Python functions with the formulas copied from the web calculators' JavaScript."""
import json, math, random, subprocess, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import coldplunge_calc as c

JS = r"""
const GAL=3.785411784,LB=0.45359237,CW=4.18,CI=2.05,LF=333.55,IN3=231,LBG=8.345;
const cases=JSON.parse(require('fs').readFileSync(0,'utf8'));const out=[];
for(const k of cases){
 if(k.t==='ice'){const us=k.us,cv=x=>us?(x-32)*5/9:x;let t1=cv(k.t1),t2=cv(k.t2),ti=cv(k.ti);if(ti>0)ti=0;
  const kg=us?k.v*GAL:k.v,Q=kg*CW*(t1-t2)*(1+Math.max(0,k.L)),q=CI*(0-ti)+LF+CW*Math.max(t2,0),ice=Q/q;
  out.push([us?ice/LB:ice,Q,us?ice/GAL:ice]);}
 else if(k.t==='vol'){const us=k.us,s=k.s,A=s==='round'?Math.PI*k.d**2/4:s==='rect'?k.l*k.w:Math.PI*k.l*k.w/4;
  const vol=x=>us?x/IN3:x/1000,brim=vol(A*k.h),full=vol(A*k.tt),disp=us?0.9*k.bw/LBG:0.9*k.bw,fill=full-disp,fd=fill/(us?1/IN3:1/1000)/A;
  const wt=us?fill*LBG:fill,foot=us?A/144:A/10000;out.push([brim,fill,fd,(wt+k.bw)/foot]);}
 else {const kd=k.W*k.H/1000,km=kd*30.4;out.push([km*k.c/100,kd*365*k.c/100]);}
}
console.log(JSON.stringify(out));
"""

def test_matches_web():
    rnd = random.Random(7); cases = []
    for _ in range(3000):
        us = rnd.random() < .5
        t1 = rnd.uniform(55, 85) if us else rnd.uniform(12, 30); t2 = rnd.uniform(33, t1 - 1) if us else rnd.uniform(0.6, t1 - .5)
        cases.append(dict(t='ice', us=us, v=rnd.uniform(20, 300), t1=t1, t2=t2, ti=rnd.uniform(-5, 31) if us else rnd.uniform(-20, 0), L=rnd.uniform(0, .5)))
        s = rnd.choice(['round', 'rect', 'oval']); h = rnd.uniform(20, 40) if us else rnd.uniform(50, 100)
        cases.append(dict(t='vol', us=us, s=s, d=rnd.uniform(30, 60), l=rnd.uniform(40, 80), w=rnd.uniform(20, 40), h=h, tt=h * .8, bw=rnd.uniform(0, 30)))
        cases.append(dict(t='ch', W=rnd.uniform(200, 2000), H=rnd.uniform(0, 24), c=rnd.uniform(10, 50)))
    js = json.loads(subprocess.run(['node', '-e', JS], input=json.dumps(cases), capture_output=True, text=True, check=True).stdout)
    for k, j in zip(cases, js):
        u = 'us' if k.get('us') else 'metric'
        if k['t'] == 'ice':
            r = c.ice_needed(k['v'], k['t1'], k['t2'], ice_temp=k['ti'], loss=k['L'], units=u); py = [r['ice'], r['heat_kj'], r['water_rise']]
        elif k['t'] == 'vol':
            try:
                r = c.tub_volume(k['s'], k['h'], k['tt'], diameter=k['d'], length=k['l'], width=k['w'], body_weight=k['bw'], units=u)
            except ValueError:
                assert j[1] <= 0; continue
            py = [r['brim'], r['fill'], r['fill_depth'], r['floor_load']]
        else:
            r = c.chiller_cost(k['W'], k['H'], cents_per_kwh=k['c']); py = [r['cost_month'], r['cost_year']]
        for a, b in zip(py, j):
            assert math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9), (k, py, j)

def test_examples():
    r = c.ice_needed(100, 65, 50, bag=10, price_per_bag=3)
    assert 80 < r['ice'] < 100 and r['bags'] == math.ceil(r['ice'] / 10)
    assert c.chiller_cost(500, 10, state='California')['cents_per_kwh'] == 30.86
    assert len(c.state_rates()['states']) == 51
    assert c.main if hasattr(c, 'main') else True

def test_cli():
    from coldplunge_calc.__main__ import main
    assert main(['ice', '100', '65', '50', '--bag', '10']) == 0
    assert main(['--metric', 'volume', 'round', '--height', '80', '--depth', '65', '--diameter', '80', '--body', '75']) == 0
    assert main(['chiller', '600', '8', '--state', 'Texas']) == 0
    assert main(['chiller', '600', '30']) == 2
