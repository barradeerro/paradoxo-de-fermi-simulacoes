"""Reproduz, a partir do código original do pacote, cada linha de resultado usada no roteiro.

Uso: python reproducao/reproduzir.py

Para cada caso: compila o .c original (sem alterar nada) em build/, roda a mesma linha de
parâmetros com o mesmo número de repetições (as sementes são o índice da repetição, fixas no código) e
compara a saída, caractere a caractere, com a linha guardada em resultados_cicloN.txt. Escreve o relatório
em reproducao/reproducao.txt (comando, linha guardada, linha nova, igual ou não).
"""
import subprocess
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
COD = RAIZ / "codigo"
BUILD = RAIZ / "build"
SAIDA = Path(__file__).with_name("reproducao.txt")
FLAGS = ["-O3", "-march=native", "-ffast-math", "-fopenmp"]   # as do cabeçalho dos .c e do briefing

# (rótulo, ciclo, programa, repetições, prefixo dos parâmetros como estão no arquivo de resultados, o que sustenta)
CASOS = [
    ("c3_uniforme_1pct", "ciclo3", "degrad", 30, "12 100 0 0 0 0 0 0 8 0.5 20 0 0 0 0.01 0.1 0 0 0 |",
     "perda uniforme de 1%: para perto de 76R e ~130 gerações (segunda decisão; mapa 1)"),
    ("c3_raro_1em10", "ciclo3", "degrad", 30, "12 100 0 0 0 0 0 0 8 0.5 20 0 0 1 0.01 0.1 0 0 0 |",
     "uma em dez perde 10% (mesma perda média): cruza (segunda decisão)"),
    ("c3_grad_G01_esp", "ciclo3", "degrad", 20, "24 60 2 2 0.1 0.2 0.8 0 8 0.5 20 0 0 1 0 0.1 0 0 0 |",
     "só especialistas, deriva 0,1 por alcance: param perto de 40R = 600 anos-luz (quarta decisão)"),
    ("c3_grad_G01_mista", "ciclo3", "degrad", 20, "24 60 2 2 0.1 0.2 0.8 0.5 8 0.5 20 0 0 1 0 0.1 0 0 0 |",
     "população mista, mesma deriva: as adaptativas passam (quarta decisão)"),
    ("c3_grad_G01_esp_melhor", "ciclo3", "degrad", 20, "24 60 2 2 0.1 0.2 0.8 0 8 0.5 20 0 1 1 0 0.1 0 0 0 |",
     "só especialistas, deriva 0,1, sonda escolhe o alvo mais parecido (best=1): param perto de 40R (quarta decisão; É ESTE O CASO DO ROTEIRO)"),
    ("c3_grad_G01_mista_melhor", "ciclo3", "degrad", 20, "24 60 2 2 0.1 0.2 0.8 0.5 8 0.5 20 0 1 1 0 0.1 0 0 0 |",
     "mista, best=1: especialistas dominam a frente no início, adaptativas a retomam quando elas travam (quarta decisão)"),
    ("c4_oculta_continua", "ciclo4", "espectro", 20, "12 200 0 0 0 0 0 0 8 0.5 20 0 1 0.1 0.1 0.04 0 0 0 0 |",
     "capacidade em uso contínuo: 0,96 após ~400 gerações (sexta decisão)"),
    ("c4_oculta_20R", "ciclo4", "espectro", 20, "12 200 0 0 0 0 0 0 8 0.5 20 0 1 0.1 0.1 0.04 0 0 0 20 |",
     "capacidade examinada a cada 20R: 0,42 (sexta decisão)"),
    ("c6_parcial_rapido", "ciclo6", "comb", 20, "0.1 3 0.02 0.5 0 1 0 30 12 1 0.3 0.1 0 1 0 |",
     "falha parcial 10%, λ=0,3, lançamentos rápidos: capacidade cai a < 0,1 (terceira decisão)"),
    ("c6_exercicio", "ciclo6", "comb", 20, "0.1 3 0.02 0.5 0 1 0 30 12 1 0.3 0.1 2 1 0 |",
     "mesma perda com exercícios regulares: 0,97 (Epílogo)"),
] + [
    (f"c6_total_th{th}_la{la}", "ciclo6", "comb", 20, f"0.1 {th} 0.02 0.5 1 1 0 60 12 0 {la} 1 0 1 1 |",
     f"falha total, vida {th} te, λ={la}: triplicar a vida (10→30) quase não muda (quinta decisão)")
    for th in (10, 30) for la in ("0.6", "0.8", "1")
]


def compilar(ciclo, prog):
    BUILD.mkdir(parents=True, exist_ok=True)
    exe = BUILD / prog
    src = COD / ciclo / f"{prog}.c"
    if not exe.exists() or exe.stat().st_mtime < src.stat().st_mtime:
        subprocess.run(["gcc", *FLAGS, str(src), "-o", str(exe), "-lm"], check=True)
    return exe


def guardada(ciclo, prefixo):
    arq = COD / ciclo / f"resultados_{ciclo}.txt"
    achadas = [l.rstrip("\n") for l in arq.open() if l.startswith(prefixo)]
    if not achadas:
        raise SystemExit(f"linha não encontrada em {arq.name}: {prefixo}")
    return achadas[0]


def main():
    linhas, iguais = [], 0
    for rot, ciclo, prog, reps, prefixo, nota in CASOS:
        exe = compilar(ciclo, prog)
        velha = guardada(ciclo, prefixo)
        entrada = velha.split("|")[0].strip() + "\n"
        t0 = time.time()
        nova = subprocess.run([str(exe), str(reps)], input=entrada, capture_output=True, text=True,
                              check=True).stdout.strip()
        ok = nova == velha
        iguais += ok
        linhas += [f"## {rot} — {nota}",
                   f"comando: echo '{entrada.strip()}' | {exe.relative_to(RAIZ)} {reps}   ({time.time() - t0:.1f} s)",
                   f"guardada: {velha}", f"nova:     {nova}", f"IGUAL: {'sim' if ok else 'NÃO'}", ""]
        print(f"{'ok ' if ok else 'DIF'} {rot}  ({time.time() - t0:.1f} s)", flush=True)
    cab = [f"# Reprodução das simulações usadas no roteiro ({time.strftime('%d/%m/%Y')})",
           f"# gcc {' '.join(FLAGS)}; {iguais}/{len(CASOS)} linhas idênticas à saída guardada", ""]
    SAIDA.write_text("\n".join(cab + linhas))


if __name__ == "__main__":
    main()
