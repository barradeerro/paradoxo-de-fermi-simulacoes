import sys
def load(f):
    d={}
    for l in open(f):
        a,b=l.split('|'); a=a.split(); d[(float(a[1]),float(a[2]),float(a[3]),int(a[7]))]=list(map(float,b.split()))
    return d
if __name__=='__main__':
  for f in sys.argv[1:]:
    d=load(f); print(f,"\n ell s | mista: cruza_com_adapt% / fracao na frente por c=0,.1,.2,.3,.5 | mista cruza% | so adapt cruza% | so espec cruza%")
    for ell in sorted({k[0] for k in d}):
        for s in sorted({k[1] for k in d}):
            g=lambda comp,i:" ".join("%3.0f"%(100*d[(ell,s,c,comp)][i]) if (ell,s,c,comp) in d else "  ." for c in (0,.1,.2,.3,.5))
            e=d.get((ell,s,0,2)); print("%3g %3g | %s | %s | %s | %s | %s"%(ell,s,g(0,1),g(0,4),g(0,0),g(1,0),"%3.0f"%(100*e[0]) if e else "."))
