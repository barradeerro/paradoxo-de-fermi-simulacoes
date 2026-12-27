# Terceira decisão, caso de 50% por falha: série longa, caixa 4x maior, exercício e mínimo (~80 s). Não altera o código original.
# Uso (da raiz do repositório): bash medicoes_50_por_cento/medir.sh "$PWD"
C="$1"; D=$(mktemp -d); cd "$D"
python3 -I - "$C/codigo/ciclo6/comb.c" <<'E'
import sys
t=open(sys.argv[1]).read()
t=t.replace('tmax=120*te','tmax=TM*te',1)
a='  if(!stop&&sn<6'; assert t.count(a)==1
t=t.replace(a,'  {int s0=(int)(t/te/5),s1=(int)((t+dt)/te/5);if(s1>s0&&na){double a=0,b=0;for(int k=0;k<na;k++){a+=Q[act[k]];b+=gn[act[k]];}fprintf(stderr,"%d %d %.5f %.5f %.2f\\n",rep,s1*5,(double)na/n,a/na,b/na);}}\n'+a)
open('s.c','w').write(t)
E
for T in 120 240 480; do gcc -O3 -march=native -ffast-math -fopenmp -DTM=$T s.c -o s$T -lm || exit 1; done
r(){ echo "$5" | OMP_NUM_THREADS=$2 timeout 100 ./s$1 $3 >$4.out 2>$4.ser || echo "TEMPO $4"; }
B="30 12 1 0.3 0.5"
r 480 4 12 serie "0.1 3 0.02 0.5 0 1 0 $B 0 1 0" &
r 480 3 3 grande "0.1 3 0.02 0.5 0 1 0 30 24 1 0.3 0.5 0 1 0" &
r 480 2 6 exerc "0.1 3 0.02 0.5 0 1 0 $B 2 1 0" &
( for q in 0.005 0.0075 0.01 0.0125 0.015 0.02 0.0225; do r 240 2 8 min$q "0.1 3 0.02 $(python3 -c "print(0.5*$q)") 0 1 0 30 12 1 0 0.5 0 1 0"; cat min$q.out; done ) &
wait
cat serie.out grande.out exerc.out
for f in serie grande exerc; do echo "$f: te n colonias capacidade geracao (media entre vivas)"; awk '{n[$2]++;f[$2]+=$3;q[$2]+=$4;g[$2]+=$5}END{for(t in n)printf "%d %d %.4f %.4f %.1f\n",t,n[t],f[t]/n[t],q[t]/n[t],g[t]/n[t]}' $f.ser | sort -n | awk '$1<=60||$1%40==0'; done
echo $D
