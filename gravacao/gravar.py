"""Fase 4: grava a execução mediana de cada simulação usada nas cenas, sem mudar a dinâmica.

Uso (raiz do repositório; Python com NumPy): python gravacao/gravar.py [caso ...]
1. copia o .c original (codigo, intocado) e insere só instruções de gravação;
2. compila o original e a cópia com as mesmas opções, roda os dois com as mesmas sementes e exige a linha-resumo
   idêntica, byte a byte (e registra se é também idêntica à guardada no pacote);
3. escolhe a execução MEDIANA pela medida do caso, nunca a mais bonita;
4. exporta build/gravadas/sim_<caso>.npz e escreve gravacao/gravacao.md.

Ciclos 3 e 4 (frente em faixa; estrelas paradas; cada estrela é ocupada uma vez): por estrela, x y z, ambiente, tipo
(0 vazia, 1 especialista, 2 adaptativa), integridade (ou capacidade), geração, instante e estrela de origem (-1 = início).
Ciclo 6 (caixa periódica; movimento retilíneo): x0, v e L; a posição em t é (x0 + v t) mod L. Eventos em ordem:
t, tipo (0 início, 1 nasce, 2 morre, 3 perde capacidade), estrela, origem, capacidade depois do evento, geração.
"""
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
COD, BUILD = RAIZ / "codigo", RAIZ / "build"
CACHE, SAIDA = RAIZ / "build/cache", RAIZ / "build/gravadas"
FLAGS = ["-O3", "-march=native", "-ffast-math", "-fopenmp"]
G1, G2 = "24 60 2 2 0.1 0.2 0.8 ", " 8 0.5 20 0 1 1 0 0.1 0 0 0"
# caso: (ciclo, programa, repetições, parâmetros, onde entra)
CASOS = {
    "d2_uniforme": ("ciclo3", "degrad", 30, "12 100 0 0 0 0 0 0 8 0.5 20 0 0 0 0.01 0.1 0 0 0", "02.1-02.4: todas perdem 1%"),
    "d2_desigual": ("ciclo3", "degrad", 30, "12 100 0 0 0 0 0 0 8 0.5 20 0 0 1 0.01 0.1 0 0 0", "02.5-02.8: uma em dez perde 10%"),
    "d3_parcial50": ("ciclo6", "comb", 20, "0.1 3 0.02 0.5 0 1 0 30 12 1 0.3 0.5 0 1 0", "04.3-04.7: cada falha tira metade"),
    "d4_especialistas": ("ciclo3", "degrad", 20, G1 + "0" + G2, "05.4: só especialistas"),
    "d4_mista": ("ciclo3", "degrad", 20, G1 + "0.5" + G2, "05.1-05.5: as retardatárias passam"),
    "d5_vida10": ("ciclo6", "comb", 20, "0.1 10 0.02 0.5 1 1 0 60 12 0 1 1 0 1 1", "06.3, 06.13-06.14: falha típica antes da estrela"),
    "d5_vida30": ("ciclo6", "comb", 20, "0.1 30 0.02 0.5 1 1 0 60 12 0 1 1 0 1 1", "06.13: a vida triplicada"),
    "d6_continua": ("ciclo4", "espectro", 20, "12 200 0 0 0 0 0 0 8 0.5 20 0 1 0.1 0.1 0.04 0 0 0 0", "07.3: usada o tempo todo"),
    "d6_rara": ("ciclo4", "espectro", 20, "12 200 0 0 0 0 0 0 8 0.5 20 0 1 0.1 0.1 0.04 0 0 0 20", "07.3-07.8: exigida a cada 20 alcances"),
}
ABRE = 'char f_[600];snprintf(f_,600,"%s_%02d.bin",getenv("GRAVAR"),rep);FILE*o_=fopen(f_,"wb");'


def trocar(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b)


def instrumentar(prog, s):
    if prog in ("degrad", "espectro"):
        s = trocar(s, " int tmp[400],buf[400];double t=0;", " float*tc_=malloc(4*n);int*pa_=malloc(4*n);"
                   "for(int i=0;i<n;i++){tc_[i]=occ[i]?0:-1;pa_[i]=-1;}\n int tmp[400],buf[400];double t=0;")
        s = trocar(s, "In[j]=I;", "In[j]=I;tc_[j]=t;pa_[j]=i;")
        a = " R.t=t;for(int i=0;i<n;i++)free(nb[i]);"
        return trocar(s, a, ' if(getenv("GRAVAR")){' + ABRE + "fwrite(&n,4,1,o_);for(int i=0;i<n;i++){float v[9]={w.x[i],w.y[i],w.z[i],"
                      "X(i),occ[i],occ[i]?In[i]:0,dep[i],tc_[i],pa_[i]};fwrite(v,4,9,o_);}fclose(o_);"
                      'fprintf(stderr,"%d %.6f\\n",rep,MEDIDA);}free(tc_);free(pa_);\n'.replace("MEDIDA", "R.I[NB-1]" if prog == "espectro" else "R.cross?1000+t:R.xmax") + a)
    s = trocar(s, " res R;memset(&R,0,sizeof R);double tmax", ''' FILE*o_=NULL;if(getenv("GRAVAR")){char f_[600];snprintf(f_,600,"%s_%02d.bin",getenv("GRAVAR"),rep);o_=fopen(f_,"wb");
  double c_[8]={n,L[0],L[1],L[2],te,Ts,dt,0};fwrite(c_,8,8,o_);for(int k=0;k<3;k++)fwrite(x[k],8,n,o_);for(int k=0;k<3;k++)fwrite(v[k],8,n,o_);}
 #define EV_(T,K,I,J,QQ,GG) do{if(o_){float v_[6]={T,K,I,J,QQ,GG};fwrite(v_,4,6,o_);}}while(0)
 for(int a=0;a<na;a++)EV_(0,0,act[a],-1,1,0);
 res R;memset(&R,0,sizeof R);double tmax''')
    s = trocar(s, "if(end[i]<=t){st[i]=modo?3:2;continue;}", "if(end[i]<=t){st[i]=modo?3:2;EV_(t,2,i,-1,Q[i],gn[i]);continue;}")
    s = trocar(s, "if(lt>0&&U(&r)<pd)Q[i]*=1-dq;", "if(lt>0&&U(&r)<pd){Q[i]*=1-dq;EV_(t,3,i,-1,Q[i],gn[i]);}")
    s = trocar(s, "nw_[nn++]=j;", "nw_[nn++]=j;EV_(t+dt,1,j,i,Q[j],gn[j]);")
    return trocar(s, " R.alive=na>0;", ' if(o_){fclose(o_);double a_=0;for(int k=0;k<na;k++)a_+=Q[act[k]];'
                  'fprintf(stderr,"%d %.6f\\n",rep,stop?(R.cross?1000+t:R.far/half):(na?a_/na:0));}\n R.alive=na>0;')


def lancando(arq, te_fim=16.0):
    """Colônias vivas e ainda capazes de lançar no instante em que a cena termina (te_fim tempos de encontro)."""
    n, te = (np.fromfile(arq, np.float64, 8)[k] for k in (0, 4))
    ev = np.fromfile(arq, np.float32, offset=64 + 48 * int(n)).reshape(-1, 6)
    ok = np.zeros(int(n), bool)
    for t, k, i in ev[:, :3]:
        if t > te_fim * te:
            break
        ok[int(i)] = int(k) in (0, 1)
    return int(ok.sum())


def compilar():
    BUILD.mkdir(parents=True, exist_ok=True)
    for ciclo, prog in {(c[0], c[1]) for c in CASOS.values()}:
        src = COD / ciclo / f"{prog}.c"
        nova = RAIZ / "gravacao" / f"{prog}_grava.c"
        nova.write_text(instrumentar(prog, src.read_text()))
        for s, e in ((src, BUILD / prog), (nova, BUILD / f"{prog}_grava")):
            subprocess.run(["gcc", *FLAGS, str(s), "-o", str(e), "-lm"], check=True)


def fazer(nome):
    ciclo, prog, reps, par, uso = CASOS[nome]
    env = {**os.environ, "OMP_NUM_THREADS": "4"}
    env.pop("GRAVAR", None)
    roda = lambda exe, e: subprocess.run([str(BUILD / exe), str(reps)], input=par + "\n", capture_output=True,  # noqa: E731
                                         text=True, env=e, check=True)
    orig = roda(prog, env).stdout
    r = roda(f"{prog}_grava", {**env, "GRAVAR": str(CACHE / nome)})
    if r.stdout != orig:
        raise SystemExit(f"{nome}: a gravação mudou o resultado\n{orig}{r.stdout}")
    guardada = next((l for l in open(COD / ciclo / f"resultados_{ciclo}.txt") if l.startswith(par + " |")), None)
    med = sorted(((float(b), int(a)) for a, b in (l.split() for l in r.stderr.splitlines())))
    assert len(med) == reps
    valor, rep = med[(reps - 1) // 2]
    if nome.startswith("d5_"):
        # 23/12/2026: a mediana só pelo alcance dava, na vida triplicada, uma das 2 execuções em 20 em que ninguém mais lança no fim.
        # Agora a execução é a mais próxima da mediana nas DUAS medidas: alcance e colônias que ainda lançam no fim da cena.
        lan = {i: lancando(CACHE / f"{nome}_{i:02d}.bin") for _, i in med}
        ml, ma = np.median(list(lan.values())), np.median([v for v, _ in med])
        sl, sa = np.std(list(lan.values())), np.std([v for v, _ in med])
        valor, rep = min(med, key=lambda q: (abs(lan[q[1]] - ml) / sl + abs(q[0] - ma) / sa, q[1]))
        print(nome, "lançam no fim:", lan, "mediana", ml, "| alcance mediano", round(float(ma), 3), "| escolhida", rep, lan[rep], valor)
    arq = CACHE / f"{nome}_{rep:02d}.bin"
    if prog == "comb":
        cab = np.fromfile(arq, np.float64, 8)
        n = int(cab[0])
        xv = np.fromfile(arq, np.float64, 6 * n, offset=64).reshape(6, n)
        ev = np.fromfile(arq, np.float32, offset=64 + 48 * n).reshape(-1, 6)
        d = dict(x0=xv[:3].T.astype(np.float32), v=xv[3:].T.astype(np.float32), L=cab[1:4], te=cab[4], vida=cab[5], dt=cab[6],
                 ev_t=ev[:, 0], ev_tipo=ev[:, 1].astype(np.int8), ev_estrela=ev[:, 2].astype(np.int32),
                 ev_origem=ev[:, 3].astype(np.int32), ev_cap=ev[:, 4], ev_ger=ev[:, 5].astype(np.int32))
        tam = f"{n} estrelas, {len(ev)} eventos"
    else:
        a = np.fromfile(arq, np.float32, offset=4).reshape(-1, 9)
        d = dict(xyz=a[:, :3], ambiente=a[:, 3], tipo=a[:, 4].astype(np.int8), cap=a[:, 5], ger=a[:, 6].astype(np.int32),
                 t=a[:, 7], origem=a[:, 8].astype(np.int32))
        tam = f"{len(a)} estrelas, {(a[:, 4] > 0).sum()} ocupadas"
    np.savez_compressed(SAIDA / f"sim_{nome}.npz", parametros=par, execucao=rep, **d)
    for i in range(reps):
        (CACHE / f"{nome}_{i:02d}.bin").unlink()
    medida = f"cruza em t = {valor - 1000:.1f}" if valor >= 1000 else f"{valor:.3f}"
    return (f"| `{nome}` | {uso} | `{par}` | {reps} | sim | {'sim' if guardada == orig else 'não'} | {rep:02d} ({medida}) | {tam} |")


if __name__ == "__main__":
    CACHE.mkdir(parents=True, exist_ok=True)
    SAIDA.mkdir(parents=True, exist_ok=True)
    compilar()
    nomes = sys.argv[1:] or list(CASOS)
    with ThreadPoolExecutor(3) as ex:
        linhas = list(ex.map(fazer, nomes))
    if nomes == list(CASOS):
        (Path(__file__).with_name("gravacao.md")).write_text(
            "# Simulações gravadas (gerado por `gravar.py`; não editar)\n\nA linha-resumo da cópia que grava é comparada, byte a byte, "
            "com a do código original compilado na mesma máquina.\n\nMedida da mediana: até onde a frente chegou, em alcances (`d2`, `d4`) ou em "
            "fração da meia caixa (`d5`, junto com o número de colônias que ainda lançam no fim da cena); capacidade no fim (`d3`: média das colônias; `d6`: na frente); quando cruza, o tempo de travessia.\n\n"
            "| Caso | Cenas | Parâmetros | Repetições | Igual ao original | Igual ao guardado no pacote | Execução mediana | Tamanho |\n"
            "|---|---|---|---|---|---|---|---|\n" + "\n".join(linhas) + "\n")
    print("\n".join(linhas))
