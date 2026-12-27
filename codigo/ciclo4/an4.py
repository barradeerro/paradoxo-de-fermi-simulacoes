import sys,numpy as np
def pred(al,d0,d1,U):
    if d0>=d1: return (d0 if U>=d0 else 0),(U*d0 if U>=d0 else 0),U*d0
    x=np.geomspace(d0,d1,200001); f=x**-al; I=np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*np.diff(x))]); F=I/I[-1]
    xf=x*f; J=np.concatenate([[0],np.cumsum((xf[1:]+xf[:-1])/2*np.diff(x))])/I[-1]
    ok=np.nonzero(U*F>=x)[0]; i=ok[-1] if len(ok) else 0
    return (x[i] if len(ok) else 0),U*J[i],U*J[-1]
def rows(f):
    for l in open(f):
        a,*b=l.split('|'); yield list(map(float,a.split())),b[0].split(),[[float(x) if x!='-' else np.nan for x in t.replace('Imax','').replace('ger','').replace('I ','',1).replace('A ','',1).split()] for t in b[1:]]
if __name__=='__main__':
  for f in sys.argv[1:]:
    print("##",f)
    for p,c,(I,Im,A,g) in rows(f):
        I,Im,g,A=map(np.array,(I,Im,g,A)); ok=~np.isnan(I); s=ok.copy(); s[:3]=False; r=rm=np.nan
        if s.sum()>=3: r=-np.polyfit(g[s],np.log(I[s]),1)[0]; rm=-np.polyfit(g[s],np.log(Im[s]),1)[0]
        W,L,ell,sv,G,cc,u,fr,M,p0,z,best,al,d0,d1,U,rho,mr,tau,Lam=p; dc,lam,mean=pred(al,d0,d1,U); e=lambda v:"%.3f"%v[ok][-1] if ok.any() else "-"
        print("W%g L%g al%g d%g-%g U%g rho%g mr%g tau%g Lam%g | cruza %s x %s | I meio %s fim %s max %s | queda medida %.1e (max %.1e) prevista %.1e media bruta %.1e dc %.3g | A %.2f->%s ger %s"%(W,L,al,d0,d1,U,rho,mr,tau,Lam,c[1],c[3],"%.3f"%I[4] if ok[4] else "-",e(I),e(Im),r,rm,lam,mean,dc,A[0],e(A),e(g)))
