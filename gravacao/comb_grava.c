/* Ciclo 6 (movel.c + capacidade de lancamento q herdada que se perde com o tempo).
 Campos extras na entrada: lam d rep r stop. Perda: eventos a taxa lam por te, q*=1-d. Sucesso da tentativa=p*q.
 rep 0 nenhum; 1 autorreparo so em uso (ha vizinho viavel no alcance): dq=r q(1-q)dt; 2 exercicios: idem, sempre; 3 referencia intacta: dq=r(1-q)dt, sempre. r por te.
 stop=1 para ao cruzar; 0 roda 120 te e registra q medio em 6 instantes. Ciclo 5: colonias de vida finita sobre estrelas em movimento retilineo (gas maxwelliano, caixa periodica).
 Unidades: alcance d=1; velocidade relativa MEDIA=1; tempo=d/v. z=vizinhos viaveis medios no alcance; tempo de encontro te=4/(3z).
 Entrada (stdin): z theta Tl p modo vfac expo nx nw refr | theta=vida/te; modo 0: sistema recolonizavel apos refr*vida; 1: esgotado para sempre.
 vfac=0 desliga o movimento. expo=1: vida exponencial. Caixa: nx x nw x nw espacamentos medios. gcc -O3 -march=native -ffast-math -fopenmp movel.c -o movel -lm */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
typedef struct{uint64_t s[4];}rng;
static uint64_t sm(uint64_t*x){uint64_t z=(*x+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
static void sd(rng*r,uint64_t k){for(int i=0;i<4;i++)r->s[i]=sm(&k);}
static inline uint64_t rl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nx(rng*r){uint64_t*s=r->s,a=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return a;}
static inline double U(rng*r){return((nx(r)>>11)+.5)/9007199254740992.0;}
static double nrm(rng*r){return sqrt(-2*log(U(r)))*cos(6.283185307179586*U(r));}

typedef struct{int cross,alive;double t,far,ever,frac,q[6],nq[6],g;}res;
static res run(double z,double th,double Tl,double p,int modo,double vf,int ex,double nx,double nw,double refr,double lam,double dq,int rp,double rr,int stop,int rep){
 rng r;sd(&r,rep*7919ULL+(uint64_t)(z*1e4)*104729+(uint64_t)(th*1e3)*31+modo+7*ex);
 double rho=z*3/(4*M_PI),sp=pow(rho,-1./3),te=4/(3*z),Ts=th*te,L[3]={nx*sp,nw*sp,nw*sp};int n=rho*L[0]*L[1]*L[2]+.5;
 double sg=vf*sqrt(M_PI)/4; /* velocidade relativa media = 4 sg/sqrt(pi) */
 double*x[3],*v[3];for(int k=0;k<3;k++){x[k]=malloc(8*n);v[k]=malloc(8*n);for(int i=0;i<n;i++){x[k][i]=U(&r)*L[k];v[k][i]=sg*nrm(&r);}}
 double*end=malloc(8*n),*Q=malloc(8*n);int*gn=calloc(n,4);double lt=lam/te,rt=rr/te;int sn=0;char*st=calloc(n,1),*ev=calloc(n,1);int*act=malloc(4*n),na=0,*next=malloc(4*n);
 double cs=fmax(1,.6*sp);int c[3];for(int k=0;k<3;k++){c[k]=(int)(L[k]/cs);if(c[k]<3)c[k]=3;}int nc=c[0]*c[1]*c[2];int*head=malloc(4*nc);
 double dt=fmin(.1,fmin(Ts/10,te/10)),t=0,half=L[0]/2;
 #define LIFE (ex?-Ts*log(U(&r)):Ts)
 double sw=fmax(1,2*sp);for(int i=0;i<n;i++)if(fabs(x[0][i]-half)<sw){st[i]=1;ev[i]=1;Q[i]=1;end[i]=LIFE*U(&r);act[na++]=i;}
 FILE*o_=NULL;if(getenv("GRAVAR")){char f_[600];snprintf(f_,600,"%s_%02d.bin",getenv("GRAVAR"),rep);o_=fopen(f_,"wb");
  double c_[8]={n,L[0],L[1],L[2],te,Ts,dt,0};fwrite(c_,8,8,o_);for(int k=0;k<3;k++)fwrite(x[k],8,n,o_);for(int k=0;k<3;k++)fwrite(v[k],8,n,o_);}
 #define EV_(T,K,I,J,QQ,GG) do{if(o_){float v_[6]={T,K,I,J,QQ,GG};fwrite(v_,4,6,o_);}}while(0)
 for(int a=0;a<na;a++)EV_(0,0,act[a],-1,1,0);
 res R;memset(&R,0,sizeof R);double tmax=8*half;if(tmax<60*Ts)tmax=60*Ts;if(!stop)tmax=120*te;double pd=1-exp(-lt*dt);int*nw_=malloc(4*n);
 for(;t<tmax&&na;t+=dt){
  if(vf>0)for(int k=0;k<3;k++)for(int i=0;i<n;i++){x[k][i]+=v[k][i]*dt;if(x[k][i]<0)x[k][i]+=L[k];else if(x[k][i]>=L[k])x[k][i]-=L[k];}
  if(vf>0||t==0){memset(head,-1,4*nc);for(int i=0;i<n;i++){int q=0;for(int k=0;k<3;k++){int g=x[k][i]/L[k]*c[k];if(g>=c[k])g=c[k]-1;q=q*c[k]+g;}next[i]=head[q];head[q]=i;}}
  int nn=0,m=0;
  for(int a=0;a<na;a++){int i=act[a];if(end[i]<=t){st[i]=modo?3:2;EV_(t,2,i,-1,Q[i],gn[i]);continue;}act[m++]=i;if(lt>0&&U(&r)<pd){Q[i]*=1-dq;EV_(t,3,i,-1,Q[i],gn[i]);}if(rp==2)Q[i]+=rt*dt*Q[i]*(1-Q[i]);if(rp==3)Q[i]+=rt*dt*(1-Q[i]);
   int g[3];for(int k=0;k<3;k++){g[k]=x[k][i]/L[k]*c[k];if(g[k]>=c[k])g[k]=c[k]-1;}int can[512],nk=0;
   for(int A=-1;A<=1;A++)for(int B=-1;B<=1;B++)for(int C=-1;C<=1;C++){int q=(((g[0]+A+c[0])%c[0])*c[1]+(g[1]+B+c[1])%c[1])*c[2]+(g[2]+C+c[2])%c[2];
    for(int j=head[q];j>=0;j=next[j]){if(st[j]==1||st[j]==3||(st[j]==2&&t<end[j]+refr*Ts))continue;double s=0;for(int k=0;k<3;k++){double d=fabs(x[k][i]-x[k][j]);if(d>L[k]/2)d=L[k]-d;s+=d*d;}if(s<=1&&nk<512)can[nk++]=j;}}
   if(!nk)continue;if(rp==1)Q[i]+=rt*dt*Q[i]*(1-Q[i]);double e=exp(-dt/Tl);int kl=0;for(double q=U(&r);q>e&&kl<200;q*=U(&r))kl++;
   for(int k=0;k<kl&&nk;k++){if(U(&r)<p*Q[i]){int w=U(&r)*nk;int j=can[w];can[w]=can[--nk];if(st[j]!=1){st[j]=1;ev[j]=1;Q[j]=Q[i];gn[j]=gn[i]+1;end[j]=t+dt+LIFE;nw_[nn++]=j;EV_(t+dt,1,j,i,Q[j],gn[j]);double d=fabs(x[0][j]-half);if(d>R.far)R.far=d;}}else{}}}
  na=m;for(int k=0;k<nn;k++)act[na++]=nw_[k];
  if(!R.cross&&R.far>=.95*half){R.cross=1;if(stop)break;}
  if(!stop&&sn<6&&t+dt>=tmax*(sn+1)/6-1e-9){double a=0;for(int k=0;k<na;k++)a+=Q[act[k]];if(na){R.q[sn]=a/na;R.nq[sn]=1;}sn++;}}
 {double a=0,b=0;for(int k=0;k<na;k++){a+=Q[act[k]];b+=gn[act[k]];}if(stop&&na){R.q[0]=a/na;R.nq[0]=1;}R.g=na?b/na:0;}
 if(o_){fclose(o_);double a_=0;for(int k=0;k<na;k++)a_+=Q[act[k]];fprintf(stderr,"%d %.6f\n",rep,stop?(R.cross?1000+t:R.far/half):(na?a_/na:0));}
 R.alive=na>0;R.t=t;R.far/=half;double e=0;for(int i=0;i<n;i++)e+=ev[i];R.ever=e/n;R.frac=(double)na/n;R.t=R.cross?.95*half/t:0;
 for(int k=0;k<3;k++){free(x[k]);free(v[k]);}free(end);free(Q);free(gn);free(st);free(ev);free(act);free(next);free(head);free(nw_);return R;}
int main(int c,char**v){int reps=atoi(v[1]);char l[300];while(fgets(l,300,stdin)){double z,th,Tl,p,vf,nx,nw,rf,la,dd,rr;int mo,ex,rp,so;if(sscanf(l,"%lf %lf %lf %lf %d %lf %d %lf %lf %lf %lf %lf %d %lf %d",&z,&th,&Tl,&p,&mo,&vf,&ex,&nx,&nw,&rf,&la,&dd,&rp,&rr,&so)!=15)continue;
 res*R=malloc(reps*sizeof(res));
 #pragma omp parallel for schedule(dynamic)
 for(int i=0;i<reps;i++)R[i]=run(z,th,Tl,p,mo,vf,ex,nx,nw,rf,la,dd,rp,rr,so,i);
 double C=0,A=0,f=0,e=0,s=0,q=0;for(int i=0;i<reps;i++){C+=R[i].cross;A+=R[i].alive;f+=R[i].far;e+=R[i].ever;s+=R[i].t;q+=R[i].frac;}l[strcspn(l,"\n")]=0;
 printf("%s | %.2f %.2f %.2f %.3f %.3f %.3f |",l,C/reps,A/reps,f/reps,e/reps,C?s/C:0,q/reps);for(int b=0;b<6;b++){double a=0,m=0;for(int i=0;i<reps;i++)if(R[i].nq[b]){a+=R[i].q[b];m++;}if(m)printf(" %.3f",a/m);else printf(" -");}{double a=0,m=0;for(int i=0;i<reps;i++)if(R[i].g>0){a+=R[i].g;m++;}printf(" | %.1f\n",m?a/m:0);}fflush(stdout);free(R);}}
