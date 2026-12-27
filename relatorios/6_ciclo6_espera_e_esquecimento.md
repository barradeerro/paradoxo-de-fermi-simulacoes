# Sondas autorreplicantes: ciclo 6, espera e esquecimento

Dec 21, 2026

**A ligação entre espera e perda de capacidade se confirma para falhas totais, mas não como colapso geral.** Se a capacidade de lançar sondas falha por inteiro, viver mais não compensa: o tempo médio até a falha precisa superar cerca de 1,1 a 1,6 tempo de encontro. Se ela só se desgasta, a linhagem segue viva, degradada até perto do mínimo que ainda permite se reproduzir.

## 1. Pergunta

Quando a espera por um vizinho viável é longa, a perda de uma capacidade ociosa interrompe a expansão?

## 2. Hipóteses

Cada colônia tem uma capacidade de lançamento q, de 0 a 1, que multiplica o sucesso das tentativas e é herdada. Enquanto a colônia espera, falhas ocorrem à taxa λ por tempo de encontro, e cada uma retira a fração d de q.

**Previsões registradas antes de rodar:**

- **Falha total (d = 1):** longevidade extra não compensa. O que conta é o tempo médio até a falha.
- **Falha parcial:** a seleção não percebe, porque um encontro dura muito e a sonda pior ainda acerta uma tentativa.

## 3. Método

O modelo une o movimento estelar do ciclo 5 e a perda de capacidade do ciclo 4. Foram 162 combinações com 20 execuções cada, 3.240 no total. Os números médios de vizinhos viáveis testados foram z = 0,1 e z = 0,3, ambos abaixo do limiar de percolação.

Três formas de manutenção, além de nenhuma:

- **Autorreparo em uso:** só funciona quando há um vizinho ao alcance.
- **Exercícios regulares:** autorreparo contínuo, mesmo sem uso, limitado pela própria capacidade restante.
- **Referência intacta:** restauração contínua a partir de um padrão que não se degrada.

**Verificação:** sem perda, o modelo repete o ciclo 5 (35% de travessias com vida de 1,5 tempo de encontro e 100% com 2).

## 4. Resultados

### Falha total: a longevidade satura

Porcentagem das execuções que atravessa a caixa, com sistemas que se esgotam:

| Falhas por tempo de encontro (λ) | z = 0,1, vida 3 | z = 0,1, vida 10 | z = 0,1, vida 30 | z = 0,3, vida 3 | z = 0,3, vida 10 | z = 0,3, vida 30 |
| --- | --- | --- | --- | --- | --- | --- |
| 0,2 | 100 | 100 | 100 | 20 | 100 | 100 |
| 0,4 | 95 | 100 | 100 | 10 | 100 | 100 |
| 0,6 | 70 | 100 | 100 | 0 | 55 | 65 |
| 0,8 | 25 | 90 | 95 | 0 | 0 | 0 |
| 1,0 | 0 | 10 | 10 | 0 | 0 | 0 |

A vida é medida em tempos de encontro. **Triplicar a vida de 10 para 30 quase não muda o limite.** O tempo médio até a falha precisa superar cerca de 1,1 tempo de encontro para z = 0,1 e cerca de 1,6 para z = 0,3. Sistemas recolonizáveis dão limites parecidos.

### Falha parcial: desgaste até um piso

Capacidade média das colônias ativas após 20 e 120 tempos de encontro, com z = 0,1, vida 3 e sistemas recolonizáveis após descanso:

| Perda por falha d | λ | Lançamentos rápidos | Lançamentos lentos |
| --- | --- | --- | --- |
| 10% | 0,03 | 0,94 → 0,71 | 0,96 → 0,92 |
| 10% | 0,1 | 0,82 → 0,33 | 0,86 → 0,75 |
| 10% | 0,3 | 0,55 → 0,09 | 0,65 → 0,32 |
| 50% | 0,1 | 0,41 → 0,17 | 0,81 → 0,81 |
| 50% | 0,3 | 0,14 → 0,05 | 0,56 → 0,54 |

Lançamentos rápidos são um a cada 0,02 unidade de tempo, e lentos, um a cada 0,5. Para alcance de 10 anos-luz, isso dá cerca de 1.500 e 38 mil anos.

**A segunda previsão valeu só no começo.** Com lançamentos rápidos, a capacidade cai inicialmente à taxa bruta, sem seleção alguma. Quando fica tão baixa que ameaça a reprodução, a seleção reaparece e a queda desacelera. As populações continuaram vivas.

**Há uma troca contraintuitiva:** quem tenta muitas vezes esconde melhor os próprios defeitos e, por isso, se degrada mais. Quem tem poucas tentativas expõe os defeitos à seleção e fica mais íntegro, mas tem menos margem. Com λ = 0,3 e d = 10%, de 25% a 40% das populações de lançamento lento se extinguiram.

### Manutenção

Capacidade final com λ = 0,3 e z = 0,1, manutenção de uma vez por tempo de encontro e lançamentos rápidos:

| Manutenção | Perda de 10% por falha | Perda de 50% por falha | Falha total |
| --- | --- | --- | --- |
| Nenhuma | 0,09 | 0,05 | Limite de λ perto de 0,9 |
| Autorreparo em uso | 0,15 | 0,07 | Não ajuda |
| Exercícios regulares | 0,97 | 0,80 | Não ajuda |
| Referência intacta | 0,97 | 0,87 | Atravessa até λ = 1,5, o maior testado |

**Exercitar a capacidade antes de precisar dela basta contra desgaste. Contra falha total, só a referência externa funcionou.** O autorreparo não recupera uma capacidade zerada por construção do modelo.

## 5. Em anos

Tempo médio mínimo até a falha total, sem referência externa: \[X\]

| Alcance (anos-luz) | Fração viável | Tempo de encontro | Tempo mínimo até a falha |
| --- | --- | --- | --- |
| 7 | 10% | 210 mil anos | cerca de 340 mil anos |
| 10 | 1% | 1 milhão de anos | cerca de 1,2 milhão de anos |
| 15 | 1% | 470 mil anos | cerca de 740 mil anos |

Não há dado empírico que diga se uma máquina que se mantém sozinha pode alcançar esses tempos. \[I\]

## 6. Limitações

- A capacidade de lançamento é usada em toda geração, o que a expõe à seleção. Capacidades exigidas mais raramente, como as do ciclo 4, não têm o mesmo piso.
- As execuções longas cobrem cerca de 80 gerações. Em alguns casos com perda de 10%, a capacidade ainda caía no fim, e o piso não está demonstrado.
- A referência intacta continua sendo suposta, não explicada. \[S\]
- Só dois valores de z foram testados. A conversão para anos vale para casos próximos deles.
- Falhas afetam cada colônia de modo independente. Falhas correlacionadas entre colônias não foram testadas.

## 7. Atualização do modelo

| Item | Situação |
| --- | --- |
| A espera destrói a capacidade de expansão | Condicional: verdadeira para falhas totais acima do limite |
| Longevidade substitui confiabilidade | Rejeitada |
| Desgaste gradual leva ao colapso da expansão | Não sustentada para a capacidade de lançamento: leva a uma linhagem degradada e viva |
| Exercícios regulares preservam a capacidade | Sustentada contra desgaste |
| Referência intacta é indispensável | Só contra falhas totais frequentes ou capacidades quase nunca exigidas |

## 8. Próximo passo

Síntese final e paradoxo de Fermi. A frase “a linhagem esquece o que não usa” precisa ser qualificada na síntese: ela vale para o que quase nunca é exigido, e não para tudo o que fica ocioso.
