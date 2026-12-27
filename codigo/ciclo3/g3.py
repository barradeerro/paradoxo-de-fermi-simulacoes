import sys
def P(W=12,L=100,ell=0,s=0,G=0,c=0,u=0,fr=0,M=8,p0=.5,z=20,ret=0,best=0,tp=1,de=0,d=.1,be=0,rho=0,mr=0): print(W,L,ell,s,G,c,u,fr,M,p0,z,ret,best,tp,"%.8g"%de,d,be,rho,mr)
k=sys.argv[1]; RAT=(.1,.2,.4,.7,1,1.5,2.5)
if k in("S1","S2","S3"):
    W,L={"S1":(12,100),"S2":(24,200),"S3":(12,200)}[k]
    for d in (.02,.05,.1,.2,.5):
        for r in RAT:
            if r*d<=1: P(W,L,d=d,de=r*d*d)
if k=="var":
    for de in (.001,.003,.01,.03): P(tp=0,de=de); P(tp=0,de=de,ret=1); P(tp=0,de=de,ret=1,best=1)
    for r in (.4,1,2.5):
        for d in (.05,.2): P(d=d,de=r*d*d,be=.1); P(d=d,de=r*d*d,ret=1); P(d=d,de=r*d*d,ret=1,best=1); P(d=d,de=r*d*d,M=4); P(d=d,de=r*d*d,z=40)
    for rho in (.05,.2):
        for f in (.2,.5,.8,1.1): P(tp=0,de=f*rho,rho=rho); P(tp=0,de=f*rho,rho=rho,mr=1)
if k in("env","env2"):
    W,L=(24,100) if k=="env" else (24,200)
    for best in (0,1):
        for tp,d,de in ((1,.1,0),(1,.1,.004),(1,.1,.01),(1,.1,.025),(0,.1,.004),(0,.1,.01)): P(W,L,ell=2,s=2,c=.2,u=.8,fr=.5,best=best,tp=tp,d=d,de=de)
if k in("grad","grad2"):
    L=60 if k=="grad" else 120
    for best in (0,1):
        for G in (0,.02,.05,.1,.2,.5):
            for fr in ((.5,0) if k=="grad" else (.5,)): P(24,L,ell=2,s=2,c=.2,u=.8,fr=fr,best=best,G=G)
