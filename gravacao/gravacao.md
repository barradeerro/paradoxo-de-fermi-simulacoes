# Simulações gravadas (gerado por `gravar.py`; não editar)

A linha-resumo da cópia que grava é comparada, byte a byte, com a do código original compilado na mesma máquina.

Medida da mediana: até onde a frente chegou, em alcances (`d2`, `d4`) ou em fração da meia caixa (`d5`, junto com o número de colônias que ainda lançam no fim da cena); capacidade no fim (`d3`: média das colônias; `d6`: na frente); quando cruza, o tempo de travessia.

| Caso | Cenas | Parâmetros | Repetições | Igual ao original | Igual ao guardado no pacote | Execução mediana | Tamanho |
|---|---|---|---|---|---|---|---|
| `d2_uniforme` | 02.1-02.4: todas perdem 1% | `12 100 0 0 0 0 0 0 8 0.5 20 0 0 0 0.01 0.1 0 0 0` | 30 | sim | sim | 00 (75.763) | 69297 estrelas, 47607 ocupadas |
| `d2_desigual` | 02.5-02.8: uma em dez perde 10% | `12 100 0 0 0 0 0 0 8 0.5 20 0 0 1 0.01 0.1 0 0 0` | 30 | sim | sim | 25 (cruza em t = 226.9) | 69640 estrelas, 67229 ocupadas |
| `d3_parcial50` | 04.3-04.7: cada falha tira metade | `0.1 3 0.02 0.5 0 1 0 30 12 1 0.3 0.5 0 1 0` | 20 | sim | sim | 10 (0.051) | 4320 estrelas, 129576 eventos |
| `d4_especialistas` | 05.4: só especialistas | `24 60 2 2 0.1 0.2 0.8 0 8 0.5 20 0 1 1 0 0.1 0 0 0` | 20 | sim | não | 06 (41.749) | 167670 estrelas, 57523 ocupadas |
| `d4_mista` | 05.1-05.5: as retardatárias passam | `24 60 2 2 0.1 0.2 0.8 0.5 8 0.5 20 0 1 1 0 0.1 0 0 0` | 20 | sim | não | 01 (cruza em t = 139.3) | 168049 estrelas, 156838 ocupadas |
| `d5_vida10` | 06.3, 06.13-06.14: falha típica antes da estrela | `0.1 10 0.02 0.5 1 1 0 60 12 0 1 1 0 1 1` | 20 | sim | sim | 00 (0.746) | 8640 estrelas, 9895 eventos |
| `d5_vida30` | 06.13: a vida triplicada | `0.1 30 0.02 0.5 1 1 0 60 12 0 1 1 0 1 1` | 20 | sim | sim | 01 (0.794) | 8640 estrelas, 35952 eventos |
| `d6_continua` | 07.3: usada o tempo todo | `12 200 0 0 0 0 0 0 8 0.5 20 0 1 0.1 0.1 0.04 0 0 0 0` | 20 | sim | sim | 07 (0.958) | 138099 estrelas, 136287 ocupadas |
| `d6_rara` | 07.3-07.8: exigida a cada 20 alcances | `12 200 0 0 0 0 0 0 8 0.5 20 0 1 0.1 0.1 0.04 0 0 0 20` | 20 | sim | sim | 15 (0.431) | 137980 estrelas, 136414 ocupadas |
