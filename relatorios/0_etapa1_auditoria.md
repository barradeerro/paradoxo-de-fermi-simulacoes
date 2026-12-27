# Sondas autorreplicantes: auditoria da Etapa 1

Dec 21, 2026

## Veredito

Nenhuma das quatro peças do modelo anterior sustenta, como estava, uma conclusão sobre a expansão galáctica. Duas são matematicamente aproveitáveis com hipóteses explícitas (reprojeto e conhecimento). O limiar de 4–10% só vale para um alcance de viagem específico. A preservação da adaptação na frente não decorre da teoria citada.

| Resultado anterior | Situação | Classe | Correção necessária |
| --- | --- | --- | --- |
| γ\_A(u) mede o crescimento da linhagem | Condicional | \[E\] | Vale como taxa quase certa por geração se o ambiente é comum a toda a geração. Se os ambientes são independentes, usar ln E\[W\] |
| Existe um ótimo interior de reprojeto | Condicional | \[E\] | Só se E\[e²\]/ω² > c + δ. Caso contrário, u\* = 0 |
| Existe uma região supercrítica | Condicional | \[E\] | Exige m₀ > exp(−max γ), com γ calculada em m₀ = 1. Vale só com baixa ocupação |
| E\[e²\] é uma constante | Rejeitado | \[E\] | E\[e²\] depende de u e da correlação ambiental, porque a arquitetura é herdada |
| O custo de reprojeto é cu | Extrapolação | \[S\] | Sem base empírica. Se o custo for tempo, otimizar γ/T(u), o que muda u\* |
| A degradação do núcleo é δu, independente do ambiente | Extrapolação | \[S\] | Zera a degradação quando u = 0. Incluir erro de cópia basal δ₀ e perda cumulativa |
| Conhecimento: há equilíbrio positivo se a > ε | Confirmado | \[E\] | Nenhuma quanto à existência |
| Esse equilíbrio é estável | Condicional | \[E\] | Só se 0 < a − ε ≤ 2. Acima disso há ciclos, caos e divergência |
| Limiar de percolação de 4–10% | Extrapolação | \[E\] o cálculo, \[I\] a origem | p\_c ≈ 2,735/z. Equivale a um alcance de 14 a 19 anos-luz |
| Seleção espacial preserva a adaptação na frente | Rejeitado como dedução | \[E\] | A teoria favorece dispersão, não adaptabilidade. Tratar como hipótese a testar |
| Valores numéricos anteriores de γ\_A | Indeterminado | \[I\] | Os parâmetros não constam do material, então não há o que reproduzir |

As classes seguem o programa: \[E\] estabelecido, \[X\] extrapolação razoável, \[S\] especulação, \[F\] limite físico, \[I\] indeterminado.

## 1.1 Modelo de reprojeto

A fórmula é consistente, mas responde a uma pergunta mais estreita do que se supunha: o crescimento quase certo, por geração, quando todas as colônias enfrentam o mesmo ambiente.

### Interpretação

O número médio de descendentes viáveis por colônia que preserva o núcleo é:

```latex
W = m_0\, e^{-(1-u)^2 e^2/2\omega^2}\, e^{-cu}\,(1-\delta u), \qquad \gamma_A(u) = E[\ln W]
```

m₀ é a descendência média sem perdas, u ∈ \[0,1\] a fração do desajuste corrigida, e o desajuste, ω a tolerância (mesma unidade de e), c o custo e δ ∈ \[0,1) a perda do núcleo. Todos os termos são adimensionais, e a taxa é por geração, não por ano.

Em processos de ramificação em ambiente aleatório, [E\[ln W\] > 0 permite sobrevivência com probabilidade positiva](https://arxiv.org/pdf/1112.5257), sob condições de regularidade. A probabilidade continua menor que 1: γ > 0 não garante sucesso.

Com ambientes independentes entre colônias, vale ln E\[W\], que nunca é menor que E\[ln W\] (Jensen). Para e gaussiano e s = E\[e²\]/ω²:

```latex
\ln E[W] = \ln m_0 - \tfrac12\ln\!\left[1+(1-u)^2 s\right] - cu + \ln(1-\delta u)
```

**Contraexemplo.** Com m₀ = 2, s = 2 e u = 0, os critérios discordam no sinal: E\[ln W\] = −0,307 e ln E\[W\] = +0,144.

| Fração da variância comum à geração | Linhagens vivas após 60 gerações |
| --- | --- |
| 0 | 20,7% ± 0,9 |
| 0,25 | 18,4% ± 0,9 |
| 0,50 | 13,8% ± 0,8 |
| 0,75 | 4,6% ± 0,5 |
| 1 | 0,5% ± 0,2 |

São 2.000 linhagens por linha, a partir de uma colônia, com descendência de Poisson. Linhagens que chegam a 20 mil colônias contam como vivas. **Espalhar-se por ambientes diferentes já protege a linhagem, mesmo sem adaptação alguma.** O modelo anterior não via isso.

### Ótimo interior

γ\_A é estritamente côncava para s > 0, e a derivada em u = 1 é negativa sempre que c ou δ é positivo. O ótimo é único:

- se s > c + δ, u\* é interior e resolve s(1−u) = c + δ/(1−δu);
- se s ≤ c + δ, u\* = 0, e reprojetar só atrapalha.

A condição passou em 2.000 sorteios de parâmetros sem violação.

Para ln E\[W\], a concavidade se perde e o ótimo pode saltar. Com c = 0,6 e δ = 0,1, u\* passa de 0 para 0,42 perto de s = 2,05. Nesse regime, a capacidade adaptativa não some aos poucos: ela deixa de compensar de uma vez.

### Região supercrítica

m₀ crítico é a descendência mínima para γ > 0.

| s | c | δ | u\* | m₀ crítico em u\* | m₀ crítico sem reprojeto |
| --- | --- | --- | --- | --- | --- |
| 0,5 | 0,6 | 0,30 | 0 | 1,28 | 1,28 |
| 1 | 0,3 | 0,10 | 0,59 | 1,38 | 1,65 |
| 2 | 0,3 | 0,10 | 0,80 | 1,44 | 2,72 |
| 4 | 0,3 | 0,10 | 0,90 | 1,47 | 7,39 |
| 4 | 0,6 | 0,30 | 0,75 | 2,29 | 7,39 |

Os parâmetros são arbitrários. O que se aproveita é a forma: o reprojeto importa muito em ambientes severos e quase nada em ambientes brandos.

### E\[e²\] não é constante

A filha herda a arquitetura já corrigida da mãe. Com θ' = θ + u(x’ − θ) e ambiente estacionário de variância σ² e correlação ρ entre gerações:

```latex
E[e^2] = \sigma^2\left[1 + \frac{u\,(1+\rho q)}{(2-u)(1-\rho q)} - \frac{2u\rho}{1-\rho q}\right], \qquad q = 1-u
```

A expressão coincide com Monte Carlo em até 0,002. Para s = 1, c = 0,3 e δ = 0,1, o modelo original dá u\* = 0,59. O corrigido dá 0,70 com ρ = 0, 0,28 com ρ = 0,9 e 0,10 com ρ = 0,99.

**Consequência:** ambientes correlacionados facilitam a expansão e, ao mesmo tempo, enfraquecem a seleção por adaptabilidade. Se o ambiente deriva sem retorno à média, E\[e²\] diverge quando u → 0, e um projeto fixo acaba falhando.

### Custo como atraso

Se reprojetar consome tempo, T(u) = T₀(1 + τu) e o que importa é γ/T. Com m₀ = 2 e os parâmetros acima, u\* cai de 0,59 (τ = 0) para 0,18 (τ = 2). O sinal de γ não muda, mas a competição pela frente depende da velocidade.

## 1.2 Dinâmica do conhecimento

O equilíbrio K\* = Kmax(1 − ε/a) existe para a > ε, mas a sua estabilidade é outra condição. Com r = a − ε, a derivada do mapa em K\* é 1 − r.

| r = a − ε | Comportamento |
| --- | --- |
| r ≤ 0 | O conhecimento se extingue |
| 0 < r ≤ 2 | K\* é estável e atrai todo K₀ entre 0 e Kmax(1 + r)/a |
| 2 < r < 2,57 (aprox.) | Ciclos de período 2, 4, 8… |
| 2,57 a 3 | Caos, com janelas periódicas |
| r > 3 | Quase toda trajetória diverge e K fica negativo |

O mapa é o logístico com parâmetro 1 + r, daí os limites. A simulação confirmou período 2 em r = 2,2, período 4 em r = 2,5 e expoente de Lyapunov +0,36 em r = 2,7. Em r = 3,1, todas as 200 trajetórias divergiram.

**O caos aqui é provavelmente artefato.** Ele exige a > 2, isto é, mais que triplicar o conhecimento em uma geração. A versão contínua da equação não oscila. Para a ≤ 1, o mapa nunca ultrapassa Kmax.

### Três omissões que importam mais que o caos

- **Várias dimensões.** O critério passa a ser o raio espectral de I − E + A maior que 1, não aᵢᵢ > εᵢ. Com aᵢᵢ = 0,05, ε = 0,2 e acoplamento 0,3, cada área morreria sozinha, mas o conjunto se sustenta (raio 1,15).
- **Complementaridade.** Se o aprendizado é limitado pela capacidade mais fraca, zerar uma delas leva todas a zero. No teste, (0,9; 0,9) vai a (0,8; 0,8), e (0,9; 0) vai à extinção.
- **Limiar mínimo.** Com ganho multiplicado por K²/(h² + K²), a > ε deixa de bastar. Para ε = 0,1 e h = 0,2, é preciso a > 0,204. Com a 1,5 vez esse valor, colônias abaixo de K = 0,16 perdem tudo.

**Perdas raras e graves** também quebram o critério. Com a = 0,12 e perda de 90% do conhecimento em 10% das gerações, a média de ε é 0,09, menor que a. Ainda assim, o conhecimento se extingue, porque E\[ln(1 − ε + a)\] = −0,049. A condição correta usa a média do logaritmo.

## 1.3 Percolação

O limiar de 4–10% não é uma constante da galáxia: ele depende do alcance de viagem. Para sistemas distribuídos ao acaso em 3D, com fração p viável e z vizinhos no alcance:

```latex
p_c \approx \frac{2{,}735}{z}, \qquad z = \tfrac{4}{3}\pi n R^3
```

O valor 2,735 deriva do [limiar publicado para esferas sobrepostas, 0,2895](https://collaborate.princeton.edu/en/publications/precise-determination-of-the-critical-threshold-and-exponents-in-/). Com 1 milhão de sistemas e z = 40, a previsão é 6,8%. O maior aglomerado reúne 0,9% dos sistemas viáveis em p = 6%, 39,5% em p = 7% e 79% em p = 8%.

Há [339 sistemas a até 10 parsecs do Sol](https://web3.arxiv.org/pdf/2104.14972v2), ou n ≈ 0,081 por pc³:

| Alcance (anos-luz) | Vizinhos z | p\_c |
| --- | --- | --- |
| 5 | 1,2 | não percola nem com p = 100% |
| 10 | 9,8 | 28% |
| 15 | 33 | 8,3% |
| 20 | 78 | 3,5% |

Assim, 4–10% equivale a supor alcance de 14 a 19 anos-luz. Abaixo de cerca de 6,5 anos-luz, uma rede estática não se conecta.

### Quatro coisas diferentes

- **Percolação geométrica:** existe um caminho de sistemas viáveis?
- **Ramificação:** cada colônia gera, em média, mais de uma?
- **Conectividade:** o grafo de alcance é conexo? Não diz se alguém o percorre.
- **Frente:** com que velocidade a ocupação avança? Pode ser zero mesmo com aglomerado infinito.

**Ramificação supercrítica não basta.** Simulei colônias que fazem 4 tentativas, uma única vez, com mp sucessos esperados. A tabela dá a fração de 24 execuções que ocupou mais de 5% de 20 mil sistemas.

| mp | Alvo cego, z = 8 | Alvo cego, z = 40 | Alvo informado, z = 8 | Alvo informado, z = 40 |
| --- | --- | --- | --- | --- |
| 1,1 | 0 | 0 | 0 | 0,21 |
| 1,3 | 0 | 0,50 | 0,42 | 0,50 |
| 1,6 | 0 | 0,71 | 0,62 | 0,62 |
| 2,0 | 0,71 | 0,79 | 0,83 | 0,83 |

Com poucos vizinhos e sem saber quais já estão ocupados, a expansão falha até com 1,6 descendente por colônia: as sondas gastam tentativas em sistemas ocupados.

### O que quebra a fórmula

- **Ambiente correlacionado.** Quando a viabilidade tem correlação espacial de 0,5 a 1 alcance, o limiar sobe. Em p = 10%, o maior aglomerado cai de 95% para 28–37% dos viáveis. Com p = 15%, volta a cerca de 90%. Para correlações maiores, a caixa simulada é pequena demais e o teste é inconclusivo.
- **Estrelas se movem.** A 20–40 km/s de velocidade relativa, uma estrela cruza 4 parsecs em 100 a 200 mil anos. [Carroll-Nellenback e colaboradores](https://ar5iv.labs.arxiv.org/html/1902.04450) mostram que esse movimento sustenta o avanço mesmo em baixa densidade. Eles supõem que sistemas ocupados assim permanecem.

**Consequência central:** se as colônias duram mais que centenas de milhares de anos, a barreira geométrica vira atraso. O que passa a decidir é a colônia continuar capaz de lançar sondas quando um vizinho viável se aproximar. \[X\]

### Antecedentes

[Landis](https://ntrs.nasa.gov/citations/19940022867) já formulou a colonização como percolação, e [Cartin](https://arxiv.org/pdf/1404.0204) a aplicou às estrelas próximas. No modelo de Landis, em rede cúbica, o limiar é 31%, o que confirma a dependência da rede.

## 1.4 Seleção espacial

A teoria não prevê que a frente preserve adaptadores. Ela prevê que a frente acumula quem chega primeiro. Em [Shine, Brown e Phillips (2011)](https://ui.adsabs.harvard.edu/abs/2011PNAS..108.5708S), os traços que se acumulam na borda são os que aumentam a dispersão, mesmo sem ganho reprodutivo.

| Elemento da biologia | Transfere? | Condição |
| --- | --- | --- |
| Traços de dispersão se acumulam na frente | Sim \[X\] | O traço precisa ser herdável e variar entre colônias |
| Acasalamento entre os mais rápidos | Não | Sondas não têm reprodução sexuada. Resta a competição entre linhagens |
| Capacidade adaptativa favorecida na frente | Não decorre | Exigiria que adaptar aumentasse a velocidade de avanço |
| Velocidade 2√(rD) | Só como referência | Supõe meio contínuo e homogêneo, com dispersão curta |
| Acúmulo de defeitos na frente | Plausível \[X\] | Frente formada por poucos fundadores e defeitos herdáveis |

### Contraexemplo à hipótese espacial

Em ambiente homogêneo, um adaptativo com crescimento r = 0,8 avança a 1,79 e um especialista com r = 1 avança a 2,00 (D = 1). O especialista toma a frente. Quando o ambiente muda, ele falha, e os adaptativos podem estar presos atrás de sistemas já ocupados.

A seleção na fronteira pode, portanto, **eliminar** a capacidade de expansão. Isso só se inverte se os adaptativos avançam mais rápido, se as manchas ambientais são curtas ou se sistemas ocupados podem ser retomados.

### Degradação na frente

[Peischl e colaboradores](https://arxiv.org/pdf/1306.1652) mostram que mutações prejudiciais se acumulam de forma constante na frente de expansões biológicas. Capacidades locais maiores desaceleram o processo. Se cada sistema equivale a um único fundador, a frente galáctica estaria no lado desfavorável. \[X\]

## Refutações e limitações

O argumento contrário mais forte já está publicado e o modelo anterior não o enfrenta. [Kowald (2015)](https://arxiv.org/pdf/1605.02169) propõe que toda cópia perca um pouco de função. Com 95% de fidelidade, a replicação para após cerca de 45 gerações.

Esse resultado depende de não haver reparo nem seleção entre cópias, e o próprio autor o trata como ilustração. No modelo binário de núcleo vale o oposto: a linhagem íntegra persiste se m₀(1 − δu) > 1, sem perda gradual. **A resposta à pergunta fundamental muda conforme a degradação é gradual em todas as cópias ou concentrada em algumas.** Isso é hoje a hipótese mais frágil do programa.

Outros pontos em aberto:

- γ > 0 descreve crescimento com espaço livre. No interior ocupado não há alvos, e em 3D a frente cresce no máximo como o quadrado do raio.
- “Tempo indefinido” não se aplica a uma galáxia finita. A pergunta testável é que fração dos sistemas viáveis é alcançada antes da parada.
- c, δ, ω, σ e as taxas de conhecimento não têm valor medido para sondas. \[I\]
- A densidade usada é local. O limiar varia com a posição na galáxia.

## Modelo espacial mínimo

Cada colônia i guarda posição, arquitetura θᵢ, traço adaptativo uᵢ (herdável), conhecimento Kᵢ e integridade Iᵢ, ambos entre 0 e 1. Cada sistema j tem ambiente xⱼ. Uma colônia faz M tentativas sobre sistemas no alcance R, com sucesso:

```latex
P_{i\to j} = p_0\, I_i\, e^{-c u_i}\, \exp\!\left[-\frac{(x_j-\theta')^2}{2\omega^2}\right], \qquad \theta' = \theta_i + u_i K_i\,(x_j-\theta_i)
```

A descendente herda θ' e recebe integridade I’ = Iᵢ(1 − δ₀ − δ₁uᵢKᵢ) + reparo. O conhecimento segue o mapa da seção 1.2 com a ≤ 1 e perda na transmissão. Sistemas ocupados não são retomados na versão básica; essa regra é testada à parte.

| Versão | O que acrescenta | Validação obrigatória |
| --- | --- | --- |
| A. Rede cúbica, ambiente uniforme | Referência matemática | Com u = 0 e I = 1, recuperar o limiar de 31% |
| B. Sistemas ao acaso, ambientes independentes | Número variável de vizinhos | Recuperar p\_c = 2,735/z |
| C. Como B, com ambiente correlacionado e recursos finitos | Manchas de tamanho ℓ e esgotamento | Reproduzir a subida do limiar com ℓ entre 0,5R e 1R |

Conclusões sobre limiares dependem da rede. A ordem de chegada entre adaptativos e especialistas deve depender menos dela, e isso será verificado comparando A, B e C.

## Próximo experimento

A questão mais importante é se especialistas mais rápidos eliminam os adaptativos da frente antes de o ambiente mudar. Ela decide a hipótese espacial e dispensa valores realistas de degradação.

**Desenho.** Duas linhagens, adaptativa (u > 0) e especialista (u = 0), começam em proporções iguais. A frente avança por um domínio alongado na versão C, sem degradação (I = 1).

**Varredura.** Custo c de 0 a 0,5, tamanho das manchas ℓ/R de 0 a 8 e severidade σ²/ω² de 0,5 a 8. Serão 100 repetições por ponto e três tamanhos de domínio.

**Medidas.** Distância até a parada, fração adaptativa na frente e fração de execuções que cruza 10 manchas.

**Critérios fixados antes de rodar:**

- A hipótese é **rejeitada** se, com c > 0 e ℓ > R, menos de 5% das execuções mantiverem adaptativos na frente após 10 manchas.
- Ela é **sustentada** se isso ocorrer em mais de 50% das execuções, em uma região que não encolhe com o tamanho do domínio.
- Entre os dois casos, o resultado é condicional, e o produto é a fronteira c × ℓ.

**Previsão a derrubar.** Manchas longas eliminam os adaptativos, e a expansão para na primeira transição severa. Se sistemas ocupados puderem ser retomados, a expansão vira intermitente em vez de parar.

Depois disso, a integridade gradual entra no modelo para confrontar o argumento de Kowald.

## Registro cumulativo

### Hipóteses

| Código | Hipótese | Estado |
| --- | --- | --- |
| H1 | A adaptação é preservada na frente | Condicional (ciclo 2): ambiente severo ou custo baixo, com alvos ao acaso. Reforçada (ciclo 3) se o ambiente deriva com a distância |
| H2 | Especialistas mais rápidos podem interromper a expansão | Não sustentada (ciclo 2): efeito de canal estreito |
| H3 | A dispersão por ambientes independentes protege sem adaptação | Apoiada no modelo sem espaço |
| H4 | A degradação gradual para a expansão sem seleção ou reparo | Confirmada (ciclo 3) para perda igual em toda cópia; defeitos raros e graves são eliminados. Ciclo 4: defeitos pequenos se acumulam devagar, e capacidades ociosas se perdem sem referência intacta |
| H5 | O movimento estelar converte barreira geométrica em atraso | Sustentada (ciclo 5): exige colônia ativa por 1 a 3 tempos de encontro. Ciclo 6: viver mais não compensa falhas totais frequentes |

### Decisões metodológicas

- Informar sempre E\[ln W\] e ln E\[W\] quando a correlação ambiental não for conhecida.
- Usar E\[e²\] dependente de u e ρ.
- Manter a ≤ 1 no mapa de conhecimento, para excluir caos artificial.
- Substituir “tempo indefinido” pela fração ocupada até a parada.
- Escolher os critérios de rejeição antes de cada simulação.

### Problemas em aberto

- [ ] Recuperar a derivação original do limiar de 4–10%
- [ ] Recuperar os parâmetros usados nos valores numéricos de γ\_A
- [ ] Medir o limiar com correlação ambiental maior que um alcance, em caixa maior
- [ ] Explicar como uma referência intacta poderia ser mantida por milhares de gerações

## Fontes e reprodução

Os cálculos estão em `auditoria_etapa1.py` (semente principal 20261221) e `auditoria_correlacao.py` (8 sementes por ponto, 400 mil sistemas). Os dois exigem numpy e scipy e rodam em menos de 2 minutos cada.

**Consultadas a partir do artigo, por leitura assistida:**

- [Kowald, 2015, JBIS 68](https://arxiv.org/pdf/1605.02169)
- [Peischl et al., 2013](https://arxiv.org/pdf/1306.1652)
- [Carroll-Nellenback et al., 2019, AJ 158, 117](https://ar5iv.labs.arxiv.org/html/1902.04450), só a primeira parte

**Consultadas apenas por resumo ou trecho:**

- [Shine, Brown e Phillips, 2011, PNAS 108](https://ui.adsabs.harvard.edu/abs/2011PNAS..108.5708S)
- [Bansaye e Böinghoff, ramificação em ambiente aleatório](https://arxiv.org/pdf/1112.5257)
- [Limiar de percolação de esferas em 3D](https://collaborate.princeton.edu/en/publications/precise-determination-of-the-critical-threshold-and-exponents-in-/)
- [Reylé et al., 2021, A&A 650, A201](https://web3.arxiv.org/pdf/2104.14972v2)
- [Landis, percolação e paradoxo de Fermi](https://ntrs.nasa.gov/citations/19940022867)
- [Cartin, 2014](https://arxiv.org/pdf/1404.0204)

Os limites do mapa logístico e a velocidade 2√(rD) são resultados clássicos, citados sem consulta a uma fonte nesta etapa.
