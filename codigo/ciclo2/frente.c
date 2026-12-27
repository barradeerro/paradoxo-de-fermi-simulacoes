/* Etapa 2-3: frente de expansao com adaptativos (u>0) e especialistas (u=0).
   Compilar: gcc -O3 -march=native -ffast-math -fopenmp frente.c -o frente -lm
   Unidades: alcance R=1; tempo = intervalo medio entre tentativas. K=1 e I=1 (sem degradacao).
   Uso: frente sim  reps W ell s c u M p0 comp(0 mista,1 so adapt,2 so espec) retoma alvo(0 aleatorio,1 melhor) npatch z theta0(0 media,1 local) freq
        frente val  reps rede(0 cubica,1 poisson) L ell p z                                   */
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
typedef struct{int cross;double xmax,t,ff;int nf,first;double occ,fall;}res;
static res sim(double Wd,double ell,double s,double c,double u,int M,double p0,int comp,int ret,int best,int np,double z,int loc,double freq,int rep){
  double D=np*(ell>1?ell:1),L=D+1;rng rw,rd;
  sd(&rw,1000003ULL*rep+(uint64_t)(ell*1000)*7919+(uint64_t)(Wd*1000)*104729+np*31+(uint64_t)(z*7));sd(&rd,rw.s[0]^0xabcdef^(uint64_t)(c*1e4)*13^((uint64_t)(s*1e3)<<20)^((uint64_t)M<<40)^((uint64_t)comp<<50));
  world w;mk(&w,L,Wd,z,ell,0,&rw);int n=w.n;char*occ=calloc(n,1);float*th=malloc(4*n),*fit=malloc(4*n);int*left=malloc(4*n),*gen=calloc(n,4);
  int*pool=NULL;int**nb=calloc(n,sizeof(int*));int*nn=calloc(n,4);(void)pool;
  heap H={malloc(4096*sizeof(ev)),0,4096};double sg=sqrt(s);
  double mu=0;int k=0;for(int i=0;i<n;i++)if(w.x[i]<1){mu+=env(&w,i);k++;}mu/=k>0?k:1;
  /* fundadores: camada x<1, projeto unico (media ambiental local da origem) */
  res R={0,0,0,0,0,-1,0,0};int no=0,na=0;
  for(int i=0;i<n;i++)if(w.x[i]<1){int A=comp==1?1:comp==2?0:U(&rd)<freq;occ[i]=A?2:1;th[i]=loc?env(&w,i):mu;float d=sg*(env(&w,i)-th[i]);fit[i]=exp(-d*d/2-(A?c*u:0));left[i]=M;push(&H,(ev){-log(U(&rd)),i,0});no++;na+=A;}
  int tmp[400],buf[400];double t=0;
  while(H.n){ev e=pop(&H);int i=e.i;if(e.g!=gen[i])continue;t=e.t;
    if(!nb[i]){nn[i]=nbr(&w,i,tmp);nb[i]=malloc(4*(nn[i]+1));memcpy(nb[i],tmp,4*nn[i]);}
    double ui=occ[i]==2?u:0,cost=exp(-c*ui);int m=0;double bw=-1;int bj=-1;
    for(int q=0;q<nn[i];q++){int j=nb[i][q];if(!occ[j]||ret){
        if(occ[j]||best){float d=sg*(1-ui)*(env(&w,j)-th[i]);double f=cost*exp(-d*d/2);if(occ[j]&&f<=fit[j]*1.0001)continue;if(f>bw){bw=f;bj=j;}}
        buf[m++]=j;}}
    if(!m)continue;
    int j=best?bj:buf[(int)(U(&rd)*m)];float d=sg*(1-ui)*(env(&w,j)-th[i]);double f=cost*exp(-d*d/2);
    if(U(&rd)<p0*f){int was=occ[j];if(was){na-=was==2;gen[j]++;}else no++;
      occ[j]=occ[i];na+=occ[i]==2;th[j]=th[i]+ui*(env(&w,j)-th[i]);fit[j]=f;left[j]=M;push(&H,(ev){t-log(U(&rd)),j,gen[j]});
      if(w.x[j]>R.xmax){R.xmax=w.x[j];if(R.xmax>=D){R.cross=1;R.first=occ[j]==2;break;}}}
    if(--left[i]>0)push(&H,(ev){t-log(U(&rd)),i,e.g});}
  R.t=t;R.occ=(double)no/n;R.fall=no?(double)na/no:0;int a=0;for(int i=0;i<n;i++)if(occ[i]&&w.x[i]>=R.xmax-1){R.nf++;a+=occ[i]==2;}R.ff=R.nf?(double)a/R.nf:0;R.xmax/=D;
  for(int i=0;i<n;i++)free(nb[i]);free(nb);free(nn);free(occ);free(th);free(fit);free(left);free(gen);free(H.h);fr(&w);return R;}
static int val(int lat,double L,double ell,double p,double z,int rep){rng r;sd(&r,77ULL*rep+5);world w;mk(&w,L,L,z,ell,lat,&r);
  double lo=-8,hi=8;for(int q=0;q<60;q++){double m=(lo+hi)/2;if(.5*erfc(m/sqrt(2))>p)lo=m;else hi=m;}
  int n=w.n;char*o=calloc(n,1);int*q=malloc(4*n),a=0,b=0,tmp[400],ok=0;for(int i=0;i<n;i++)if(w.x[i]<1&&env(&w,i)>lo){o[i]=1;q[b++]=i;}
  while(a<b){int i=q[a++];if(w.x[i]>=L-1.05){ok=1;break;}int m=nbr(&w,i,tmp);for(int k=0;k<m;k++)if(!o[tmp[k]]&&env(&w,tmp[k])>lo){o[tmp[k]]=1;q[b++]=tmp[k];}}
  free(o);free(q);fr(&w);return ok;}
int main(int c,char**v){int reps=atoi(v[2]);
  if(!strcmp(v[1],"val")){int k=0;
    #pragma omp parallel for reduction(+:k) schedule(dynamic)
    for(int i=0;i<reps;i++)k+=val(!atoi(v[3]),atof(v[4]),atof(v[5]),atof(v[6]),atof(v[7]),i);
    printf("%.3f\n",(double)k/reps);return 0;}
  /* modo sim: le linhas de parametros da entrada padrao */
  char l[512];while(fgets(l,512,stdin)){double W,ell,s,cc,u,p0,z,freq;int M,comp,ret,best,np,loc;
    if(sscanf(l,"%lf %lf %lf %lf %lf %d %lf %d %d %d %d %lf %d %lf",&W,&ell,&s,&cc,&u,&M,&p0,&comp,&ret,&best,&np,&z,&loc,&freq)!=14)continue;
    res*R=malloc(reps*sizeof(res));
    #pragma omp parallel for schedule(dynamic)
    for(int i=0;i<reps;i++)R[i]=sim(W,ell,s,cc,u,M,p0,comp,ret,best,np,z,loc,freq,i);
    double cr=0,keep=0,k10=0,xm=0,ff=0,t=0,fa=0,oc=0;for(int i=0;i<reps;i++){cr+=R[i].cross;keep+=R[i].cross&&R[i].ff>0;k10+=R[i].cross&&R[i].ff>=.1;xm+=R[i].xmax;fa+=R[i].fall;oc+=R[i].occ;if(R[i].cross){ff+=R[i].ff;t+=R[i].t;}}
    /* colunas: params | cruza, cruza_com_adapt, cruza_com>=10%adapt, xmax/D, fracadapt_frente|cruza, tempo|cruza, fracadapt_total, ocupacao */
    l[strcspn(l,"\n")]=0;printf("%s | %.3f %.3f %.3f %.3f %.3f %.1f %.3f %.3f\n",l,cr/reps,keep/reps,k10/reps,xm/reps,cr?ff/cr:-1,cr?t/cr:-1,fa/reps,oc/reps);fflush(stdout);free(R);}
}
