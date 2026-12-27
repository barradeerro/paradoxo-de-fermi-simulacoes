# Sondas autorreplicantes: simulações do vídeo "O paradoxo de Fermi: o que chega do outro lado"

Código, saídas e relatórios das simulações usadas no vídeo do canal Barra de Erro.

## Leia antes

- **O código e os relatórios foram escritos por uma inteligência artificial.** Nada aqui foi revisado por pares.
- **Quase todos os valores de entrada foram escolhidos, não medidos.** Com outros valores, os resultados mudam.
- As simulações mostram que uma expansão *pode* parar por certos mecanismos. Não mostram que alguma tenha existido, nem que alguma tenha parado.
- Cada mecanismo foi estudado em separado. A história contínua do vídeo foi montada para o vídeo; nenhuma simulação a contém inteira.
- Trate o conjunto como um exercício exploratório.

## O que há em cada pasta

| Pasta | Conteúdo |
|---|---|
| `codigo/` | Programas originais (C e Python) e a saída guardada de cada etapa |
| `relatorios/` | Os sete relatórios, da auditoria inicial à síntese final |
| `reproducao/` | Refaz as linhas de resultado usadas no vídeo e as compara com as guardadas |
| `medicoes_50_por_cento/` | Medidas extras do caso em que cada falha tira metade da capacidade |
| `gravacao/` | Cópias dos programas que também gravam a execução usada nas imagens do vídeo |

As cópias de `gravacao/` só acrescentam a gravação. A linha de resumo delas é comparada, byte a byte, com a do programa original; a tabela está em `gravacao/gravacao.md`.

## De onde sai cada resultado do vídeo

| No vídeo | Programa | Relatório |
|---|---|---|
| Erros iguais param a expansão; erros concentrados, não | `codigo/ciclo3/degrad.c` | ciclo 3 |
| A repetição esconde a perda de capacidade | `codigo/ciclo6/comb.c` | ciclo 6 |
| As especialistas travam e as retardatárias passam | `codigo/ciclo3/degrad.c` | ciclo 3 |
| A falha chega antes da estrela | `codigo/ciclo6/comb.c` | ciclo 6 |
| O que não é usado se desgasta | `codigo/ciclo4/espectro.c` | ciclo 4 |

Para converter distâncias em anos-luz, o vídeo supõe que cada sonda alcança 15 anos-luz (10 na cena da espera entre encontros). É uma escolha, não uma medida.

## Como reproduzir

Linux, `gcc` com OpenMP e Python 3 (NumPy só para `gravacao/`):

```
python reproducao/reproduzir.py
```

O script compila os programas em `build/`, roda os casos com as mesmas sementes e escreve `reproducao/reproducao.txt`. Na máquina usada para o vídeo, 14 das 16 linhas saem idênticas às guardadas. As outras duas (sonda que escolhe o alvo mais parecido) diferem por pouco: o desempate depende do arredondamento do compilador e do processador. A conclusão não muda.

## Limites conhecidos

- O exercício regular das capacidades conteve o desgaste gradual; não foi mostrado que ele evite a falha total de uma peça.
- As 13 mil gerações do vídeo são uma extrapolação para o diâmetro da galáxia, muito além do que foi simulado.
- Os relatórios foram mantidos como escritos, com as ressalvas que já traziam sobre fontes consultadas só em resumo.

## Licenças

Código: MIT (`LICENSE`). Relatórios: CC BY 4.0 (`LICENSE-relatorios.md`).

---

**English.** Code, outputs and reports (in Portuguese) for the simulations in the video "The Fermi Paradox: What Reaches the Other Side". Code and reports were written by an artificial intelligence and have not been peer reviewed; almost all input values were chosen, not measured. Run `python reproducao/reproduzir.py` to reproduce the results used in the video.
