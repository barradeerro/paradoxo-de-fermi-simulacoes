# Sondas autorreplicantes: síntese final

Dec 21, 2026

**A resposta é condicional.** Existe uma classe matematicamente consistente de linhagens que atravessa uma galáxia. Não há base empírica para dizer se ela é fisicamente alcançável. A própria dinâmica evolutiva pode interromper a expansão, mas não de forma inevitável. Expansão por tempo ilimitado não foi demonstrada.

## Resposta à pergunta fundamental

Uma linhagem mantém a expansão, nos modelos estudados, se cumprir quatro condições:

1. **Descendência suficiente.** Mais de um sucesso por colônia, com folga para alvos já ocupados.
2. **Durabilidade.** A capacidade de lançamento precisa durar mais que a espera por um vizinho viável, quando eles são raros.
3. **Manutenção ativa.** Reparo e exercício regular contra defeitos pequenos, e uma referência intacta contra falhas totais frequentes ou capacidades quase nunca exigidas.
4. **Adaptação, se o ambiente muda com a distância.** Com média estável, especialistas bastam.

Quando uma condição falha, o resultado mais comum não é extinção imediata. É uma linhagem que para, ou que segue viva em versão degradada.

## Critérios de conclusão do programa

| Pergunta | Resposta | Classe |
| --- | --- | --- |
| Existe uma classe consistente de sistemas expansivos? | Sim, nos modelos | \[E\] como matemática |
| Ela resiste a degradação e heterogeneidade? | Sim, com reparo e exercício. Sem reparo, só cruza se a perda por geração for muito pequena | \[X\] |
| A adaptação persiste na frente? | Depende: sim com ambiente severo ou que deriva, não com média estável e alvos bem escolhidos | \[X\] |
| A especialização pode interromper a expansão? | Sim, se o ambiente deriva e não há adaptativos. Em canais estreitos, também pode bloquear | \[X\] |
| Os parâmetros são fisicamente plausíveis? | Desconhecido | \[I\] |
| O que é limite fundamental? | Ver abaixo |  |
| O que é robusto entre modelos? | Ver abaixo |  |

### Limites fundamentais e dificuldades de engenharia

- **Limites físicos \[F\]:** velocidade finita, galáxia finita e distância entre estrelas. Eles determinam tempo e conectividade, mas nenhum proibiu a expansão nos modelos.
- **Restrições matemáticas \[E\]:** sem variação, a seleção não corrige perdas. Uma frente não vê um defeito que não afeta a reprodução.
- **Engenharia:** fidelidade de cópia, taxa de reparo, alcance e vida útil.
- **Em aberto \[I\]:** se uma máquina pode se manter sozinha por 10 mil a 1 milhão de anos.

### O que se manteve e o que não se manteve

| Robusto entre os modelos testados | Dependente de premissas |
| --- | --- |
| Crescimento positivo não garante avanço espacial | Vantagem de adaptativos na frente |
| Perda igual em toda cópia se acumula | Valor de qualquer perda crítica |
| Defeitos invisíveis à reprodução escapam da seleção | Paradas por bloqueio de especialistas |
| Movimento estelar transforma distância em espera | Vida mínima em anos |
| Longevidade não substitui confiabilidade | Fração viável dos sistemas |

## O que mais pesa

Combinei os critérios dos ciclos 5 e 6 em 400 mil combinações de cinco parâmetros. As faixas são arbitrárias, então a fração de casos favoráveis não é uma probabilidade. A ordem de importância é o que se aproveita.

| Parâmetro | Faixa sorteada | Influência total |
| --- | --- | --- |
| Fração de sistemas viáveis | 0,1% a 100% | 0,6 |
| Vida da colônia | mil a 10 milhões de anos | 0,5 |
| Tempo médio até a falha | mil a 100 milhões de anos | 0,4 |
| Alcance da sonda | 5 a 20 anos-luz | 0,3 |
| Intervalo entre lançamentos | cem a 100 mil anos | 0,2 a 0,3 |

Os valores são índices de Sobol e somam mais que 1 porque os parâmetros interagem. O alcance tem a faixa mais estreita, o que reduz sua influência. O critério combinado acertou 47 das 54 combinações de falha total do ciclo 6, e errou perto do limite.

## Consequências para o paradoxo de Fermi

As quatro perguntas têm respostas diferentes e não devem ser somadas em uma só.

### 1. Uma linhagem pode surgir?

**Indeterminado. \[I\]** Nada nesta investigação informa a frequência de civilizações nem a viabilidade de construir a primeira sonda. [Sandberg, Drexler e Ord (2018)](https://arxiv.org/pdf/1806.02404) mostram que, quando a incerteza é tratada de forma realista, há chance substancial de não haver mais ninguém. Nesse caso, a ausência de sinais não exigiria explicação.

### 2. Pode iniciar a colonização?

**Possível em princípio, sem demonstração. \[X\]** A janela pré-adaptativa foi tratada no modelo como um único fator de sucesso. Trânsito, frenagem e primeira fabricação não foram modelados. **Esta é a maior lacuna do programa.**

### 3. Pode manter a expansão?

**Condicional. \[X\]** Vale se as quatro condições acima se mantiverem. É aqui que os ciclos contribuem.

### 4. Pode deixar vestígios observáveis?

**Sim, mas a busca atual é incompleta.** [Haqq-Misra e Kopparapu (2011)](https://www.arxiv.org/abs/1111.1212) desenvolvem um método para medir essa incompletude, e sondas de 1 a 10 metros escapariam de quase todas as buscas feitas. [Ellery (2025)](https://arxiv.org/abs/2510.00082) argumenta que o processamento de asteroides seria difícil de separar de processos naturais e propõe procurar assinaturas isotópicas na Lua.

### Visita recente em uma galáxia parcialmente ocupada

Com a fórmula de estado estacionário de [Carroll-Nellenback et al. (2019)](https://ar5iv.labs.arxiv.org/html/1902.04450), a chance de um sistema passar 1 milhão de anos sem visita é:

| Tempo de encontro | Vida = 1,1 encontro | Vida = 2 encontros | Vida = 5 encontros |
| --- | --- | --- | --- |
| 100 mil anos | 40% | 0,7% | cerca de 0 |
| 1 milhão de anos | 91% | 61% | 45% |
| 5 milhões de anos | 98% | 91% | 85% |

Uma galáxia com colônias ativas é compatível com um Sistema Solar sem visita recente, se os sistemas viáveis forem raros. **Isso não explica a ausência de vestígios antigos.** Ao longo de 4,5 bilhões de anos, uma expansão sustentada quase certamente passaria por aqui. O argumento então depende de quanto tempo os vestígios duram e de quão bem procuramos.

### O que se pode concluir

O argumento forte de Tipler, de que a ausência de sondas prova a ausência de civilizações, exige que a expansão seja quase automática. Os modelos mostram que ela depende de condições exigentes. Isso enfraquece o argumento, mas **não prova que existam outras civilizações nem que sondas sejam inviáveis.** Estar sozinho continua compatível com tudo o que foi encontrado.

## Onde minhas previsões erraram

| Ciclo | Previsão | Resultado |
| --- | --- | --- |
| 2 | Manchas longas eliminam adaptativos e param a expansão | Errada: paradas somem em canal largo |
| 2 | Retomar sistemas ajuda adaptativos | Errada: prejudica |
| 3 | Limiar de defeitos perto de probabilidade = gravidade | Correta de 0,05 a 0,5 |
| 4 | Fórmula para a queda com defeitos pequenos | Sentido certo, valor até cerca de 20 vezes maior que o medido |
| 5 | Vida mínima igual ao tempo de encontro | Correta para sistemas recolonizáveis; até 3 vezes menor que o necessário nos esgotados |
| 6 | Seleção não percebe desgaste parcial | Correta só no início |

Também corrigi uma formulação minha: “a linhagem esquece o que não usa” vale para capacidades quase nunca exigidas, não para tudo o que fica ocioso.

## O que não foi feito

- Trânsito, frenagem e fabricação inicial.
- Comunicação entre colônias, prevista na Etapa 5 do programa. Ela poderia servir como fonte da referência intacta ou espalhar erros.
- Núcleo com seis capacidades distintas, previsto na Etapa 4. Usei uma ou duas variáveis.
- Reaquisição de adaptabilidade por especialistas, prevista na Etapa 3.
- Rotação galáctica e variação da densidade estelar.
- Predação ou conflito entre linhagens.
- Revisão por outra pessoa. Todo o código e a análise vêm de uma única fonte.

Por isso, trate este conjunto como um estudo exploratório, não como resultado pronto para publicação científica.

## Relatórios e fontes

- [Etapa 1, auditoria e registro cumulativo](0_etapa1_auditoria.md)
- [Ciclo 2, competição na frente](2_ciclo2_competicao_na_frente.md)
- [Ciclo 3, degradação](3_ciclo3_degradacao.md)
- [Ciclo 4, defeitos pequenos e silenciosos](4_ciclo4_defeitos_pequenos_e_silenciosos.md)
- [Ciclo 5, escala galáctica](5_ciclo5_escala_galactica.md)
- [Ciclo 6, espera e esquecimento](6_ciclo6_espera_e_esquecimento.md)
- [Kowald (2015)](https://arxiv.org/pdf/1605.02169), sobre catástrofe de erros em sondas

Sandberg, Haqq-Misra e Ellery foram consultados só por resumos e trechos. O argumento de Tipler foi consultado por fontes secundárias. A análise de sensibilidade está em `sensibilidade.py`.
