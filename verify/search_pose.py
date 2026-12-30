"""Enumerate indexed controls independently. Python 3.11+, no bpy required."""
from itertools import product
from math import radians,sin,cos
import json
GOALS={"L":{"disc":[123.413,-1.1746,-17.9574],"screen":[90.5163,0.5494,-12.1489],"axis":[101,0,-14]},"R":{"disc":[-123.5545,3.1698,-6.7954],"screen":[-90.4502,-1.4827,-5.628],"axis":[-101,0,-6]}}
TOL=.07

def point(p,hand,indices):
    # Rotate trunnion about Y, swivel about Z, then attach to its side.
    r,t,c=indices
    x,y,z=p
    a,b=radians(c),radians(t)*hand
    x,z=x*cos(a)+z*sin(a),z*cos(a)-x*sin(a)
    x,y=x*cos(b)-y*sin(b),x*sin(b)+y*cos(b)
    return (hand*(101+x),hand*y,z-2*r)

def solve():
    all_results={}
    for k,side in [('L',1),('R',-1)]:
        marks={'disc':(22.79,0,0),'screen':(-10.66,0,0),'axis':(0,0,0)}
        results=[]
        for q in product(range(9),range(-10,11),range(-4,13)):
            d=max(abs(x-y) for name,v in marks.items() for x,y in zip(point(v,side,q),GOALS[k][name]))
            results.append((d,q))
        results.sort()
        passing=[q for d,q in results if d<=TOL]
        if len(passing)!=1 or len(results)!=3213:raise ValueError('Solution count or search grid changed')
        all_results[k]=dict(tested=len(results),settings=list(passing[0]),solutions=len(passing),
            error_mm=round(results[0][0],7),next_best_mm=round(results[1][0],7))
    return all_results
if __name__=='__main__':print('UNIQUE',json.dumps(solve(),sort_keys=True))
