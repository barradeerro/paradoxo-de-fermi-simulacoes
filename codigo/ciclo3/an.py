import sys,numpy as np
def rows(f):
    for l in open(f):
        a,*b=l.split('|'); yield list(map(float,a.split())),b[0].split(),[[float(x) if x!='-' else np.nan for x in t.replace('Imax','').replace('ger','').replace('I ','',1).replace('A ','',1).split()] for t in b[1:]]
for f in sys.argv[1:]:
    print("##",f)
    for p,c,(I,Im,A,g) in rows(f):
        I,g,A=map(np.array,(I,g,A)); ok=~np.isnan(I); s=ok.copy(); s[:4]=False
        r=np.nan
        if s.sum()>=3: r=-np.polyfit(g[s],np.log(I[s]),1)[0]
        W,L,ell,sv,G,cc,u,fr,M,p0,z,ret,best,tp,de,d,be,rho,mr=p
        n=ok.sum()
        print("W%g L%g s%g G%g fr%g M%g z%g ret%g best%g tp%g d%g mu/d=%.2f de=%.5f be%g rho%g mr%g | cruza %s xmed %s | I5 %.3f Ifim %.3f Imax %.3f decl/de=%.2f | A %.2f->%.2f ger %.0f"%(W,L,sv,G,fr,M,z,ret,best,tp,d,de/d/d,de,be,rho,mr,c[1],c[3],I[4] if n>4 else np.nan,I[ok][-1] if n else np.nan,np.array(Im)[ok][-1] if n else np.nan,r/de if de else 0,A[0],A[ok][-1] if n else np.nan,g[ok][-1] if n else np.nan))
