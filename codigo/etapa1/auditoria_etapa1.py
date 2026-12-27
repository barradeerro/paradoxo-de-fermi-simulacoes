"""Auditoria da Etapa 1 - sistemas autorreplicantes. Reprodutivel: python3 auditoria_etapa1.py
Requer numpy e scipy. Todos os parametros sao ARBITRARIOS (ilustrativos), exceto onde indicado."""
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

rng = np.random.default_rng(20261221)
def title(t): print("\n=== " + t + " ===")

# ---------------------------------------------------------------- 1.1
# s = sigma^2/omega^2, e ~ N(0, sigma^2)
def gq(u, m0, s, c, d): return np.log(m0) - (1-u)**2*s/2 - c*u + np.log(1-d*u)
def ga(u, m0, s, c, d): return np.log(m0) - .5*np.log(1+(1-u)**2*s) - c*u + np.log(1-d*u)
U = np.linspace(0, 1, 200001)

title("1.1a otimo do modelo original: condicao s > c+d, varredura aleatoria")
bad = 0
for _ in range(2000):
    s, c, d = rng.uniform(0, 3), rng.uniform(0, 1.5), rng.uniform(0, .9)
    V = gq(U[::20], 1, s, c, d); i = V.argmax()
    if abs(s-(c+d)) > 1e-2 and ((i > 0) != (s > c+d)): bad += 1
    if i == len(V)-1: bad += 1
print("violacoes em 2000 sorteios:", bad)

title("1.1b quase certo (E ln W) x esperado (ln E W); m0=2,s=2,u=0,c=d=0")
print("analitico: E ln W = %.4f ; ln E W = %.4f" % (gq(0,2,2,0,0), ga(0,2,2,0,0)))
def bpre(shared, G=60, R=4000, cap=20000, m0=2., s=2., u=0., c=0., d=0.):
    """Poisson(W) filhos; fracao 'shared' da variancia de e e comum a geracao. Retorna P(sobreviver ou atingir cap)."""
    Z = np.ones(R, int); done = np.zeros(R, bool)
    for g in range(G):
        for r in np.nonzero((Z > 0) & ~done)[0]:
            e = np.sqrt(s*shared)*rng.normal() + np.sqrt(s*(1-shared))*rng.normal(size=Z[r])
            W = m0*np.exp(-(1-u)**2*e*e/2 - c*u)*(1-d*u)
            Z[r] = rng.poisson(W.sum())
            if Z[r] >= cap: done[r] = True
    return (Z > 0).mean()
for sh in (0, .25, .5, .75, 1.):
    p = bpre(sh, R=2000)
    print("fracao compartilhada %.2f: P(viva em 60 geracoes) = %.3f +- %.3f" % (sh, p, np.sqrt(p*(1-p)/2000)))

title("1.1c versao ln E W: descontinuidade do otimo (c=.6,d=.1)")
c, d = .6, .1
prev = None
for s in np.arange(.5, 8.01, .5):
    v = ga(U, 1, s, c, d); print("s=%.1f u*_esperado=%.3f u*_qc=%.3f" % (s, U[v.argmax()], U[gq(U,1,s,c,d).argmax()]))
f = lambda s: ga(U[1000:],1,s,c,d).max() - ga(0,1,s,c,d)
ss = np.arange(.5, 8, .01); us = np.array([U[ga(U,1,s,c,d).argmax()] for s in ss]); j = np.diff(us).argmax()
print("salto em s=%.2f: u* de %.3f para %.3f ; condicao local s/(1+s)>c+d exigiria s>%.3f" % (ss[j+1], us[j], us[j+1], (c+d)/(1-c-d)))

title("1.1d regiao supercritica do modelo original: m0 critico = exp(-max_u gamma|m0=1)")
for s in (.5, 1, 2, 4):
    for c, d in ((.1,.02),(.3,.1),(.6,.3)):
        v = gq(U,1,s,c,d); i=v.argmax(); print("s=%.1f c=%.1f d=%.2f: u*=%.3f m0c(u*)=%.3f m0c(u=0)=%.3f m0c(u=1)=%.3f" % (s,c,d,U[i],np.exp(-v[i]),np.exp(-v[0]),np.exp(-v[-1])))

title("1.1e E[e^2] depende de u: arquitetura herdada theta'=theta+u(x'-theta), ambiente AR(1) rho")
def Ee2(u, rho):
    q=1-u; return 1+u*(1+rho*q)/((2-u)*(1-rho*q))-2*u*rho/(1-rho*q)
def mc(u, rho, N=4000, T=600):
    x=rng.normal(size=N); th=np.zeros(N); acc=[]
    for t in range(T):
        x=rho*x+np.sqrt(1-rho**2)*rng.normal(size=N); e=x-th
        if t>200: acc.append((e*e).mean())
        th+=u*e
    return np.mean(acc)
for rho in (0,.5,.9,.99):
    print("rho=%.2f "%rho+"  ".join("u=%.1f: %.3f (MC %.3f)"%(u,Ee2(u,rho),mc(u,rho)) for u in (.1,.3,.6,.9)))
print("rho->1 (passeio aleatorio, passo sigma_p): E[e2]=sigma_p^2/(1-(1-u)^2) diverge em u->0")
for rho in (0,.5,.9,.99):
    s,c,d=1.,.3,.1; V=-(1-U)**2*s*Ee2(U,rho)/2-c*U+np.log(1-d*U)
    print("rho=%.2f s=1 c=.3 d=.1: u*=%.3f gamma-ln m0=%.3f (modelo original: u*=%.3f, %.3f)"%(rho,U[V.argmax()],V.max(),U[gq(U,1,s,c,d).argmax()],gq(U,1,s,c,d).max()))

title("1.1f custo como atraso: taxa por tempo r=gamma/(1+tau u)")
for tau in (0,.5,2):
    V=gq(U,2,1.,.3,.1)/(1+tau*U); print("tau=%.1f: u*=%.3f, r=%.4f"%(tau,U[V.argmax()],V.max()))

# ---------------------------------------------------------------- 1.2
title("1.2a mapa do conhecimento, eps=0.1, Kmax=1, K0 aleatorio (200)")
def orbit(a, eps=.1, n=6000, K0=None):
    K=rng.uniform(.01,.99,200) if K0 is None else K0; lyap=np.zeros_like(K); mn=K.copy()
    with np.errstate(all='ignore'):
        for t in range(n):
            if t>2000: lyap+=np.log(np.abs(1-eps+a-2*a*K)+1e-300)
            K=(1-eps)*K+a*K*(1-K); mn=np.fmin(mn,K)
            K=np.where(np.abs(K)>1e6,np.nan,K)
    tail=[]
    with np.errstate(all='ignore'):
        for t in range(64): K=(1-eps)*K+a*K*(1-K); tail.append(K)
    return K,lyap/(n-2001),mn,np.array(tail)
for r in (-.05,.5,1.5,1.99,2.2,2.5,2.7,2.9,3.1):
    a=r+.1; K,L,mn,t=orbit(a); esc=np.isnan(K).mean()
    ok=~np.isnan(K); per=len(np.unique(np.round(t[:,ok][:,0],5))) if ok.any() else 0
    print("a-eps=%.2f K*=%.3f escapam=%.2f minK=%.3f periodo=%s Lyap=%.3f"%(r,1-.1/a,esc,np.nanmin(mn),per if per<64 else ">=64",np.nanmean(L) if ok.any() else np.nan))

title("1.2b multidimensional: raio espectral, nao a_ii>eps_i")
eps=np.array([.2,.2]); A=np.array([[.05,.3],[.3,.05]])
print("a_ii=.05<eps=.2, acoplamento .3: raio =%.3f"%max(abs(np.linalg.eigvals(np.diag(1-eps)+A))))
K=np.array([.01,.01]);
for _ in range(2000): K=(1-eps)*K+(1-K)*(A@K)
print("estado final:",K)
K=np.array([.9,.9]); a=np.array([.5,.5]); eps=np.array([.1,.1])
def liebig(K,n=5000):
    for _ in range(n): K=(1-eps)*K+a*K.min()*(1-K)
    return K
print("Liebig (aprendizado limitado pelo minimo): inicio (.9,.9)->",liebig(np.array([.9,.9]))," inicio (.9,0)->",liebig(np.array([.9,0.])))

title("1.2c limiar: ganho a K * K^2/(h^2+K^2) * (1-K)")
def fmax(h):
    k=np.linspace(1e-6,1,200001); g=k**2/(h**2+k**2)*(1-k); return g.max(),k[g.argmax()]
for h in (.1,.2,.4):
    g,k=fmax(h); eps_=.1; ac=eps_/g; a=1.5*ac
    F=lambda K:a*K**2/(h**2+K**2)*(1-K)-eps_
    print("h=%.1f: a_c=%.3f (= %.2f eps), K na sela-no=%.3f; para a=1.5a_c: limiar K=%.3f, equilibrio=%.3f"%(h,ac,ac/eps_,k,brentq(F,1e-6,k),brentq(F,k,1)))

title("1.2d eps aleatorio: E[a]>E[eps] nao basta")
a=.12; ep=np.array([0.,.9]); pr=np.array([.9,.1])
print("a=.12; eps=0 (90%%) ou .9 (10%%): E eps=%.3f; E ln(1-eps+a)=%.4f"%(ep@pr,pr@np.log(1-ep+a)))
K=np.full(5000,.5)
for t in range(3000):
    e=np.where(rng.random(5000)<.1,.9,0.); K=(1-e)*K+a*K*(1-K)
print("mediana de K apos 3000 geracoes: %.2e"%np.median(K))

# ---------------------------------------------------------------- 1.3
title("1.3a percolacao em grafo geometrico 3D (caixa periodica)")
def giant(n,z,p=1.,seed=0):
    g=np.random.default_rng(seed); X=g.random((n,3)); X=X[g.random(n)<p]; R=(3*z/(4*np.pi*n))**(1/3)
    pr=cKDTree(X,boxsize=1).query_pairs(R,output_type='ndarray'); N=len(X)
    _,l=connected_components(coo_matrix((np.ones(len(pr),bool),(pr[:,0],pr[:,1])),shape=(N,N)),directed=False)
    return np.bincount(l).max()/N
for z in (2.,2.4,2.6,2.735,2.9,3.2,4.):
    print("z=%.3f "%z+"  ".join("N=%d: %.3f"%(n,np.mean([giant(n,z,seed=k) for k in range(8)])) for n in (10000,40000,160000)))
print("fracao p com z=40; previsao p_c=2.735/40=%.4f"%(2.735/40))
for p in (.04,.06,.07,.08,.10):
    print("p=%.2f gigante/ocupaveis=%.3f"%(p,np.mean([giant(1000000,40,p,k) for k in range(4)])))
print("alcance implicado por p_c, n=0.10 sistemas/pc^3 (densidade local aproximada):")
for pc in (.04,.10):
    z=2.735/pc; R=(3*z/(4*np.pi*.1))**(1/3); print("p_c=%.2f -> z=%.1f, R=%.2f pc = %.1f anos-luz"%(pc,z,R,R*3.2616))
for ly in (5,10,15,20):
    z=.1*4/3*np.pi*(ly/3.2616)**3; print("R=%d al -> z=%.2f, p_c=%s"%(ly,z,"%.3f"%(2.735/z) if z>2.735 else "nao percola nem com p=1"))

title("1.3b ramificacao x espaco: cada colonia faz m tentativas (uma vez), alvo aleatorio no alcance, sucesso p; alvo ocupado=perda")
def spread(z,mp,m=4,n=60000,seed=0,informed=False):
    g=np.random.default_rng(seed); X=g.random((n,3)); R=(3*z/(4*np.pi*n))**(1/3); T=cKDTree(X,boxsize=1)
    p=mp/m; occ=np.zeros(n,bool); s0=g.integers(n); occ[s0]=True; q=[s0]; tot=1
    while q:
        i=q.pop(0); nb=np.array([j for j in T.query_ball_point(X[i],R) if j!=i],int)
        if informed: nb=nb[~occ[nb]]
        if len(nb)==0: continue
        for j in (g.choice(nb,m) if not informed else g.choice(nb,min(m,len(nb)),replace=False)):
            if g.random()<p and not occ[j]: occ[j]=True; q.append(int(j)); tot+=1
    return tot/n
for inf in (False,True):
    for z in (8,40):
        print("alvo informado" if inf else "alvo cego","z=%d "%z+"  ".join("mp=%.1f: P(>5%%)=%.2f med=%.2f"%(mp,np.mean(v>.05),np.mean(v[v>.05]) if (v>.05).any() else 0) for mp in (.9,1.1,1.3,1.6,2.,3.) for v in [np.array([spread(z,mp,seed=k,informed=inf,n=20000) for k in range(24)])]))
title("1.3c validade da rede estatica: tempo para cruzar o alcance")
for v in (20,40): print("v_rel=%d km/s: 4 pc em %.0f mil anos"%(v,4/(v*1.0227e-6)/1e3))

# ---------------------------------------------------------------- 1.4
title("1.4 frentes: velocidade 2 sqrt(rD), adaptativo paga custo")
for rA,DA,rS,DS in ((.8,1,1,1),(.8,1.5,1,1)):
    print("rA=%.1f DA=%.1f vA=%.3f | rS=%.1f DS=%.1f vS=%.3f"%(rA,DA,2*np.sqrt(rA*DA),rS,DS,2*np.sqrt(rS*DS)))
