import sys
from collections import defaultdict
def curve(f):
    d=defaultdict(list)
    for l in open(f):
        a,b=l.split('|');a=a.split();b=list(map(float,b.split()));d[float(a[0])].append((float(a[1]),*b))
    return d
def thc(v):
    v=sorted(v)
    for (t0,c0,*_),(t1,c1,*_) in zip(v,v[1:]):
        if c0<.5<=c1: return t0+(t1-t0)*(.5-c0)/(c1-c0)
    return 0 if v[0][1]>=.5 else None
if __name__=='__main__':
    for f in sys.argv[1:]:
        print("##",f)
        for z,v in curve(f).items():
            t=thc(v); print("z=%g theta_c=%s |"%(z,"%.2f"%t if t is not None else ">4")," ".join("%.2f:%.2f"%(x[0],x[1]) for x in v),"| veloc:"," ".join("%.2f"%x[5] for x in v),"| visit:"," ".join("%.2f"%x[4] for x in v),"| ativa:"," ".join("%.2f"%x[6] for x in v))
