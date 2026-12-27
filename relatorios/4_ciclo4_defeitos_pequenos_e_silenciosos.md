# Sondas autorreplicantes: ciclo 4, defeitos pequenos e silenciosos

Dec 21, 2026

**O resultado positivo do ciclo 3 não sobrevive intacto.** Quando defeitos pequenos predominam, a integridade cai devagar e sem piso. O maior risco, porém, é outro: capacidades raramente usadas se perdem sem que a seleção perceba. Só o reparo contra uma referência intacta resolveu esse caso. Os parâmetros são arbitrários.

## 1. Pergunta

A seleção na frente ainda contém a degradação quando há defeitos de muitos tamanhos e quando alguns ficam ocultos?

## 2. Hipóteses

Cada cópia recebe, em média, U defeitos. O tamanho d vai de dmin a 0,5, com frequência proporcional a d elevado a −α. Com α = 0, todos os tamanhos são igualmente comuns. Com α = 1 ou 2, os pequenos predominam.

**Previsão registrada antes de rodar:** existe um tamanho crítico, abaixo do qual a frente não elimina defeitos. Ele ocorre onde a taxa de defeitos menores iguala o próprio tamanho. A queda seria a soma dos defeitos abaixo dele.

## 3. Método

O modelo é o do ciclo 3, com 132 combinações de parâmetros e 20 execuções em cada (2.640 no total). Os domínios têm largura de 12R ou 24R e comprimento de 100R a 400R.

Dois tipos de perda silenciosa:

- **Atraso:** o defeito só afeta o sucesso τ gerações depois.
- **Exame:** o defeito atinge uma capacidade exigida apenas em faixas espaçadas por Λ alcances. Fora delas, ninguém nota a perda.

O reparo dependente só age sobre dano manifesto. O reparo por referência age também sobre o oculto. O ruído nas quedas medidas é de cerca de 0,00005 por geração.

## 4. Resultados

### Espectro de defeitos, sem reparo

Queda da integridade por geração, em partes por 100 mil, para largura 24R, comprimento 200R e dmin = 0,001:

| Distribuição | U = 0,01 | U = 0,03 | U = 0,1 | U = 0,3 |
| --- | --- | --- | --- | --- |
| α = 0, tamanhos uniformes | sem queda detectável | sem queda detectável | cerca de 6 | cerca de 11 |
| α = 1, pequenos predominam | cerca de 1 | cerca de 3 | 11 | 82 |
| α = 2, pequenos dominam | cerca de 1 | 5 | 13 | 50 |

Valores até cerca de 5 se confundem com o ruído. Em domínios de 400R, a queda para α = 1 e U = 0,1 continua em 11, sem sinal de estabilizar.

**A seleção reduz muito a perda, mas não a zera.** Para α = 1 e U = 0,1, a perda bruta seria de 800, e a frente a reduz a 11.

**Minha previsão acertou o sentido e errou o tamanho.** Ela superestima a queda em cerca de 10 vezes para α = 1 e 3 vezes para α = 2. A seleção é mais eficaz que o argumento do tamanho crítico sugere.

### Reparo

Com ρ = 0,02, os dois tipos de reparo estabilizaram as quatro combinações testadas. Com ρ = 0,005, a queda diminuiu, mas continuou em três ou quatro delas. Um reparo de 2% por geração basta para taxas de até 0,3 defeito por cópia.

### Perdas atrasadas

Com um único tamanho (d = 0,1 e U = 0,04), a frente resiste a atrasos de até 10 gerações. Com 20, a integridade passa a cair 21 por 100 mil. Com espectro α = 1, a queda sobe de 20 para 57 entre atraso 0 e 20. Os dois reparos voltaram a estabilizar.

### Capacidades raramente usadas

Integridade média da capacidade oculta após 200R, cerca de 400 gerações, com d = 0,1 e U = 0,04:

| Intervalo entre exames | Sem reparo | Reparo dependente | Reparo por referência |
| --- | --- | --- | --- |
| Uso contínuo | 0,96 | 0,96 | 0,97 |
| 5R | 0,76 | 0,80 | 0,89 |
| 10R | 0,59 | 0,65 | 0,88 |
| 20R | 0,42 | 0,40 | 0,85 |
| 40R | 0,28 | 0,30 | 0,83 |
| 80R | 0,32 | 0,26 | 0,85 |

**É o mesmo defeito, com a mesma frequência.** Em uso contínuo, a seleção o elimina. Com exames raros, a capacidade se perde quase como se não houvesse seleção. O reparo dependente quase não ajuda, porque não vê o dano.

Esse é o mecanismo da preocupação original do programa: uma linhagem pode crescer e, ao mesmo tempo, perder a capacidade de evoluir.

## 5. Tentativas de refutação

- **Domínio duas vezes mais longo:** a queda persiste com a mesma taxa.
- **Defeitos ainda menores (dmin = 0,0001):** a queda diminui, porque cada defeito pesa menos, mas não some.
- **Ambiente com deriva e alvos informados:** resultado semelhante. A queda é de 14 por 100 mil com U = 0,1, e desaparece com reparo de 2%. Os adaptativos dominam a frente.

## 6. O que isso significa em escala galáctica

Extrapolação grosseira, com as premissas do ciclo 3: 13 mil gerações para 100 mil anos-luz e parada após uma perda acumulada de cerca de 75%. \[X\]

| Caso | Queda por geração | Consequência |
| --- | --- | --- |
| α = 1, U = 0,03, sem reparo | 0,000015 | Atravessa com cerca de 80% da integridade |
| α = 1, U = 0,1, sem reparo | 0,00011 | No limite: sobram cerca de 23% |
| Capacidade examinada a cada 20R, sem reparo | 0,0019 | Perdida em cerca de 5.500 anos-luz |

A primeira linha está dentro do ruído e é só indicativa. A velocidade da perda pode mudar em trajetos muito maiores que os simulados.

## 7. Limitações

- O reparo por referência supõe um padrão que nunca se degrada. O modelo o postula, não o demonstra. \[S\]
- Informação digital pode ser copiada com erro arbitrariamente baixo se houver redundância suficiente. \[E\] Isso não garante que as máquinas que a leem e executam continuem íntegras.
- Os exames foram testados só com largura 12R, e no caso de 80R houve apenas dois exames completos.
- Não há reposição de capacidades por comunicação entre colônias.
- Não há dado empírico para U, α, ρ ou Λ. \[I\]

## 8. Atualização do modelo

| Item | Situação |
| --- | --- |
| Perda crítica maior que zero só com seleção | Rejeitada como estabilidade estrita quando defeitos pequenos predominam |
| Seleção torna a perda lenta | Sustentada |
| Reparo é necessário para estabilizar | Sustentada se os pequenos predominam; dispensável com tamanhos uniformes e U baixo |
| Reparo dependente é suficiente | Rejeitada para capacidades pouco usadas; sustentada para defeitos com atraso |
| Referência externa intacta | Passa a ser exigência do modelo para preservar capacidades ociosas |

**A classe expansiva encontrada até aqui** precisa de quatro coisas: descendência suficiente, adaptação se o ambiente deriva, reparo ativo e um modo de testar capacidades que não estão em uso.

## 9. Próximo passo

Escala galáctica com movimento estelar. A questão é se o movimento das estrelas remove os bloqueios ou apenas os adia quando as colônias têm vida finita.

**Critérios fixados agora:**

- Barreiras de conectividade são **temporárias** se, abaixo do limiar de percolação, a fração ocupada crescer com o tempo e a expansão cruzar o domínio para alguma vida útil finita.
- São **efetivas** se a frente parar mesmo com vida útil igual ao tempo de encontro entre estrelas.
- O resultado principal será a vida útil mínima da colônia, em anos, como função do alcance da sonda.
