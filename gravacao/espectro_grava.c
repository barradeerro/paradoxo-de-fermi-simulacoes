#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
#define NM 96
typedef struct{uint64_t s[4];}rng;
static uint64_t sm(uint64_t*x){uint64_t z=(*x+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
static void sd(rng*r,uint64_t k){for(int i=0;i<4;i++)r->s[i]=sm(&k);}
static inline uint64_t rl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nx(rng*r){uint64_t*s=r->s,a=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return a;}
static inline double U(rng*r){return((nx(r)>>11)+.5)/9007199254740992.0;}
static double nrm(rng*r){return sqrt(-2*log(U(r)))*cos(6.283185307179586*U(r));}
typedef struct{int n;float*x,*y,*z,*e;char*he;int*head,*next;int cx,cy,cz;double ell;float k[4][NM];}world;
static float env(world*w,int i){ if(w->he[i])return w->e[i]; float S=0,X=w->x[i],Y=w->y[i],Z=w->z[i];
  for(int m=0;m<NM;m++)S+=cosf(w->k[0][m]*X+w->k[1][m]*Y+w->k[2][m]*Z+w->k[3][m]);
  w->e[i]=S*sqrtf(2.f/NM);w->he[i]=1;return w->e[i];}
static void mk(world*w,double L,double Wd,double z,double ell,int lat,rng*r){
  double dens=z/(4./3*M_PI),V=L*Wd*Wd;
  if(lat){int l=(int)L,q=(int)Wd;w->n=l*q*q;}else{double m=dens*V;w->n=(int)(m+sqrt(m)*nrm(r)+.5);}
  int n=w->n;w->x=malloc(4*n);w->y=malloc(4*n);w->z=malloc(4*n);w->e=malloc(4*n);w->he=calloc(n,1);w->next=malloc(4*n);w->ell=ell;
  w->cx=(int)ceil(L)+1;w->cy=w->cz=(int)ceil(Wd)+1;int nc=w->cx*w->cy*w->cz;w->head=malloc(4*nc);for(int i=0;i<nc;i++)w->head[i]=-1;
  for(int i=0;i<n;i++){ if(lat){int q=(int)Wd;w->x[i]=.999*(i/(q*q))+.01;w->y[i]=.999*((i/q)%q)+.01;w->z[i]=.999*(i%q)+.01;}
    else{w->x[i]=U(r)*L;w->y[i]=U(r)*Wd;w->z[i]=U(r)*Wd;}
    if(ell<=0){w->e[i]=nrm(r);w->he[i]=1;}
    int c=((int)w->x[i]*w->cy+(int)w->y[i])*w->cz+(int)w->z[i];w->next[i]=w->head[c];w->head[c]=i;}
  for(int m=0;m<NM&&ell>0;m++){for(int d=0;d<3;d++)w->k[d][m]=nrm(r)/ell;w->k[3][m]=6.2831853*U(r);}}
static void fr(world*w){free(w->x);free(w->y);free(w->z);free(w->e);free(w->he);free(w->next);free(w->head);}
static int nbr(world*w,int i,int*o){int c=0,a=w->x[i],b=w->y[i],d=w->z[i];
  for(int p=a>0?a-1:0;p<=a+1&&p<w->cx;p++)for(int q=b>0?b-1:0;q<=b+1&&q<w->cy;q++)for(int r=d>0?d-1:0;r<=d+1&&r<w->cz;r++)
    for(int j=w->head[(p*w->cy+q)*w->cz+r];j>=0;j=w->next[j])if(j!=i){float X=w->x[i]-w->x[j],Y=w->y[i]-w->y[j],Z=w->z[i]-w->z[j];if(X*X+Y*Y+Z*Z<=1.f&&c<400)o[c++]=j;}
  return c;}
typedef struct{double t;int i,g;}ev;
typedef struct{ev*h;int n,cap;}heap;
static void push(heap*H,ev e){if(H->n==H->cap){H->cap*=2;H->h=realloc(H->h,H->cap*sizeof(ev));}int i=H->n++;while(i&&H->h[(i-1)/2].t>e.t){H->h[i]=H->h[(i-1)/2];i=(i-1)/2;}H->h[i]=e;}
static ev pop(heap*H){ev r=H->h[0],e=H->h[--H->n];int i=0;for(;;){int c=2*i+1;if(c>=H->n)break;if(c+1<H->n&&H->h[c+1].t<H->h[c].t)c++;if(H->h[c].t>=e.t)break;H->h[i]=H->h[c];i=c;}H->h[i]=e;return r;}

/* Ciclo 4: espectro de defeitos, perdas silenciosas, reparo. gcc -O3 -march=native -ffast-math -fopenmp espectro.c -o espectro -lm
 Entrada: W L ell s G c u freq M p0 z best | alfa dmin dmax U | rho modrep tau Lam
 Cada copia recebe Poisson(U) defeitos; tamanho d com densidade ~ d^-alfa em [dmin,dmax] (dmin=dmax: tamanho unico). I*=1-d.
 modrep 0 dependente: I+=rho I(1-I), so sobre o dano ja manifesto; 1 referencia: I+=rho(1-I), age tambem sobre o dano oculto.
 tau: geracoes ate o defeito afetar o sucesso (0=imediato, max 32). Lam>0: o defeito atinge capacidade Q usada so em faixas de 1.5R a cada Lam (exame);
 fora delas nao afeta o sucesso, e o reparo dependente so age em colonias dentro das faixas. */
#define NB 10
typedef struct{int cross;double xmax,t;double I[NB],Im[NB],A[NB],gen[NB];int rc[NB];}res;
static res sim(double*P,int rep){
 double Wd=P[0],L=P[1],ell=P[2],s=P[3],G=P[4],c=P[5],u=P[6],freq=P[7],p0=P[9],z=P[10],al=P[12],d0=P[13],d1=P[14],UU=P[15],rho=P[16],Lam=P[19];int M=P[8],ret=0,best=P[11],mr=P[17],tau=P[18];double eU=exp(-UU);
 rng rw,rd;uint64_t h=rep*1000003ULL+7;for(int i=0;i<20;i++){union{double d;uint64_t u;}q;q.d=P[i];h=(h^q.u)*0x100000001b3ULL;h^=h>>29;}
 sd(&rw,h);sd(&rd,h^0x5bd1e995);world w;mk(&w,L+1,Wd,z,ell,0,&rw);int n=w.n;double sg=sqrt(s);
 char*occ=calloc(n,1);float*th=malloc(4*n),*fit=malloc(4*n),*In=malloc(4*n),*Pd=tau?malloc(4L*n*tau):NULL;int*left=malloc(4*n),*gen=calloc(n,4),*dep=calloc(n,4),**nb=calloc(n,sizeof(int*)),*nn=calloc(n,4);
 int*list=malloc(4*n);int nl=0;
 #define ZN(i) (Lam<=0||(w.x[i]>Lam/2&&fmod(w.x[i],Lam)<1.5))
 #define X(i) (s>0?sg*env(&w,i)+G*w.x[i]:G*w.x[i])
 heap H={malloc(4096*sizeof(ev)),0,4096};double mu=0;int k=0;for(int i=0;i<n;i++)if(w.x[i]<1){mu+=X(i);k++;}mu/=k?k:1;
 res R;memset(&R,0,sizeof R);int bin=0;
 for(int i=0;i<n;i++)if(w.x[i]<1){int A=U(&rd)<freq;occ[i]=A?2:1;th[i]=mu;In[i]=1;if(tau)for(int q=0;q<tau;q++)Pd[(long)i*tau+q]=1;double d=X(i)-mu;fit[i]=exp(-d*d/2-(A?c*u:0));left[i]=M;push(&H,(ev){-log(U(&rd)),i,0});list[nl++]=i;}
 float*tc_=malloc(4*n);int*pa_=malloc(4*n);for(int i=0;i<n;i++){tc_[i]=occ[i]?0:-1;pa_[i]=-1;}
 int tmp[400],buf[400];double t=0;
 while(H.n){ev e=pop(&H);int i=e.i;if(e.g!=gen[i])continue;t=e.t;
  if(!nb[i]){nn[i]=nbr(&w,i,tmp);nb[i]=malloc(4*(nn[i]+1));memcpy(nb[i],tmp,4*nn[i]);}
  double ui=occ[i]==2?u:0,cost=exp(-c*ui);int m=0;double bw=-1;int bj=-1;
  for(int q=0;q<nn[i];q++){int j=nb[i][q];if(!occ[j]||ret){if(occ[j]||best){double d=(1-ui)*(X(j)-th[i]),f=cost*exp(-d*d/2);if(occ[j]&&f<=fit[j]*1.0001)continue;if(f>bw){bw=f;bj=j;}}buf[m++]=j;}}
  if(!m)continue;int j=best?bj:buf[(int)(U(&rd)*m)];double d=(1-ui)*(X(j)-th[i]),g=exp(-c*ui-d*d/2);
  if(U(&rd)<p0*g*(ZN(j)?In[i]:1)){double I=In[i];
   double l=1;for(double q=U(&rd);q>eU;q*=U(&rd)){double y=U(&rd),dd=d0>=d1?d0:fabs(al-1)<1e-9?d0*pow(d1/d0,y):pow(pow(d0,1-al)+y*(pow(d1,1-al)-pow(d0,1-al)),1/(1-al));l*=1-dd;}
   if(!tau)I*=l;else{float*a=Pd+(long)i*tau,*b=Pd+(long)j*tau;I*=a[0];for(int q=1;q<tau;q++)b[q-1]=a[q];b[tau-1]=l;if(rho>0&&mr)for(int q=0;q<tau;q++)b[q]+=rho*(1-b[q]);}
   if(rho>0){if(mr)I+=rho*(1-I);else if(ZN(j))I+=rho*I*(1-I);}if(I>1)I=1;
   if(!occ[j]||g*I>fit[j]){if(occ[j])gen[j]++;else list[nl++]=j;occ[j]=occ[i];th[j]=th[i]+ui*(X(j)-th[i]);In[j]=I;tc_[j]=t;pa_[j]=i;fit[j]=g*I;dep[j]=dep[i]+1;left[j]=M;push(&H,(ev){t-log(U(&rd)),j,gen[j]});
    if(w.x[j]>R.xmax){R.xmax=w.x[j];while(bin<NB&&R.xmax>=L*(bin+1)/NB){double si=0,mx=0,sa=0,sg2=0;int nf=0;for(int q=nl-1;q>=0;q--){int a=list[q];if(w.x[a]>=R.xmax-1.5){si+=In[a];if(In[a]>mx)mx=In[a];sa+=occ[a]==2;sg2+=dep[a];nf++;}}
      R.I[bin]=si/nf;R.Im[bin]=mx;R.A[bin]=sa/nf;R.gen[bin]=sg2/nf;R.rc[bin]=1;bin++;}
     if(bin==NB){R.cross=1;break;}}}}
  if(--left[i]>0)push(&H,(ev){t-log(U(&rd)),i,e.g});}
 if(getenv("GRAVAR")){char f_[600];snprintf(f_,600,"%s_%02d.bin",getenv("GRAVAR"),rep);FILE*o_=fopen(f_,"wb");fwrite(&n,4,1,o_);for(int i=0;i<n;i++){float v[9]={w.x[i],w.y[i],w.z[i],X(i),occ[i],occ[i]?In[i]:0,dep[i],tc_[i],pa_[i]};fwrite(v,4,9,o_);}fclose(o_);fprintf(stderr,"%d %.6f\n",rep,R.I[NB-1]);}free(tc_);free(pa_);
 R.t=t;for(int i=0;i<n;i++)free(nb[i]);free(nb);free(nn);free(occ);free(th);free(fit);free(In);free(Pd);free(left);free(gen);free(dep);free(list);free(H.h);fr(&w);return R;}
int main(int c,char**v){int reps=atoi(v[1]);char l[512];while(fgets(l,512,stdin)){double P[20];char*p=l;int k=0;for(;k<20;k++){char*q;P[k]=strtod(p,&q);if(q==p)break;p=q;}if(k<20)continue;
 res*R=malloc(reps*sizeof(res));
 #pragma omp parallel for schedule(dynamic)
 for(int i=0;i<reps;i++)R[i]=sim(P,i);
 l[strcspn(l,"\n")]=0;double cr=0,x=0;for(int i=0;i<reps;i++){cr+=R[i].cross;x+=R[i].xmax;}
 printf("%s | cruza %.2f xmed %.1f | I",l,cr/reps,x/reps);double s,q;
 #define PR(f) for(int b=0;b<NB;b++){s=q=0;for(int i=0;i<reps;i++)if(R[i].rc[b]){s+=R[i].f[b];q++;}if(q)printf(" %.3f",s/q);else printf(" -");}
 PR(I) printf(" | Imax");PR(Im) printf(" | A");PR(A) printf(" | ger");PR(gen) printf("\n");fflush(stdout);free(R);}}
