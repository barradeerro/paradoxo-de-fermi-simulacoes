# Sondas autorreplicantes: ciclo 3, degradação

Dec 21, 2026

**O que decide a expansão é a forma do defeito, não só a perda média.** Defeitos raros e graves são eliminados na frente. Perdas pequenas presentes em toda cópia se acumulam e param a expansão, salvo se houver reparo. Os parâmetros são arbitrários: aproveitam-se as formas e as razões.

## 1. Pergunta

A seleção entre linhagens compensa a perda de função por cópia prevista por [Kowald (2015)](https://arxiv.org/pdf/1605.02169)? E os corredores dos especialistas resistem a um ambiente que muda com a distância?

## 2. Hipóteses

- **Perda uniforme:** toda cópia perde a fração δ. Todas são iguais, e a seleção não tem o que escolher.
- **Defeito raro:** com probabilidade μ, a cópia perde a fração d. A perda média é δ = μd.
- **Previsão registrada antes de rodar:** a frente elimina defeitos quando μ < d, aproximadamente. O argumento: a linhagem intacta perde μ de seu crescimento, e a defeituosa perde d.

## 3. Método

Cada colônia tem integridade I, de 0 a 1, que multiplica o sucesso de suas tentativas e é herdada. O restante segue o ciclo 2, com M = 8, p₀ = 0,5 e z = 20.

- **Domínios:** 12R × 100R, 12R × 200R e 24R × 200R (largura × comprimento).
- **Volume:** cerca de 5.700 simulações, com 20 ou 30 por ponto.
- **Reparo dependente:** I aumenta ρI(1 − I), ou seja, o reparo piora junto com a sonda.
- **Reparo por referência:** I aumenta ρ(1 − I), com um padrão intacto disponível.
- **Gradiente:** o ambiente médio deriva G tolerâncias (ω) por alcance.

**Verificação:** sem perda, I permanece em 1. Com δ = 0,01 e reparo dependente ρ = 0,1, a simulação dá I = 0,908, igual ao valor analítico.

## 4. Resultados

### Perda uniforme: a expansão para

A queda por geração é igual a δ, sem compensação alguma. Com δ = 1%, nenhuma execução cruzou 100R: a parada vem em média a 76R, depois de cerca de 130 gerações. Permitir a retomada de sistemas não ajudou.

Isso confirma o mecanismo de Kowald dentro das premissas dele.

**Quanto seria tolerável?** Neste modelo a parada ocorre perto de 1,4/δ gerações. Supondo alcance de 15 anos-luz e duas gerações por alcance, 100 mil anos-luz exigem cerca de 13 mil gerações. A perda por cópia teria de ficar abaixo de aproximadamente 0,01%. \[X\] O valor depende de M e p₀. Como a galáxia é finita, a perda não precisa ser zero.

### Defeitos raros: existe um limiar

Integridade média na frente, na metade e no fim do domínio de 24R × 200R:

| Gravidade d | μ/d = 0,4 | μ/d = 1 | μ/d = 1,5 | μ/d = 2,5 |
| --- | --- | --- | --- | --- |
| 0,05 | 0,98 → 0,98 | 0,95 → 0,94 | 0,91 → 0,88 | 0,82 → 0,75 |
| 0,1 | 0,96 → 0,96 | 0,89 → 0,90 | 0,81 → 0,80 | 0,51 → 0,35 |
| 0,2 | 0,93 → 0,92 | 0,78 → 0,82 | 0,62 → 0,58 | para a 35R |
| 0,5 | 0,78 → 0,79 | 0,47 → 0,53 | para a 10R | não testado |

**O limiar fica perto de μ = d, como previsto, em gravidades de 0,05 a 0,5.** Em d = 0,02 o padrão é parecido, mas a dinâmica é lenta demais para um veredito.

O limiar em perda média é, portanto, cerca de d². Com a mesma perda média de 1%, o sistema se sustenta se 10% das cópias perdem 10%, e para se todas perdem 1%.

### Reparo

| Perda uniforme δ | ρ | Reparo dependente | Reparo por referência |
| --- | --- | --- | --- |
| 0,010 | 0,05 | estável, I = 0,81 | estável, I = 0,84 |
| 0,025 | 0,05 | cruza, I = 0,50 | estável, I = 0,68 |
| 0,040 | 0,05 | para a 62R | estável, I = 0,57 |
| 0,100 | 0,20 | estável, I = 0,49 | estável, I = 0,71 |
| 0,160 | 0,20 | para a 18R | estável, I = 0,61 |

Se o reparo depende da própria sonda, ele falha quando a perda se aproxima da taxa de reparo. Uma referência intacta remove esse colapso na faixa testada. **Guardar um padrão externo de medida importa mais que copiar melhor.** Se esse padrão pode ser copiado sem erro por milhares de gerações é outra questão. \[I\]

### Gradiente ambiental: a adaptação volta a ser necessária

Com s = 2, ℓ = 2R e largura 24R, em 20 execuções por ponto:

| Deriva G por alcance | Só especialistas cruzam 60R | Fração adaptativa no fim de 120R, com melhor alvo |
| --- | --- | --- |
| 0 | 100% | 0 |
| 0,02 | 100% | 0,15 |
| 0,05 | 90–95% | 1 |
| 0,1 | 0%, param a 40R | 1 |
| 0,2 | 0%, param a 21–24R | 1 |
| 0,5 | 0%, param a 11R | 1 |

Os corredores dos especialistas dependiam da média estável. Com deriva, os adaptativos começam como minoria na frente e a retomam quando os especialistas travam. Todas as populações mistas cruzaram. Não houve o aprisionamento que eu temia na Etapa 1.

## 5. Tentativas de refutação

- **Domínio maior.** Dobrar largura e comprimento não reduziu o limiar. Alongar sem alargar o reduz um pouco: em d = 0,1 e μ = d, I termina em 0,86 com 12R e em 0,90 com 24R. Frentes estreitas perdem linhagens intactas por acaso.
- **Alvos informados.** Com ambiente variável, o limiar cai. Em d = 0,1, a integridade é estável para μ/d = 0,4, mas declina para μ/d = 1 (0,84 → 0,79).
- **Menos tentativas (M = 4).** Mesmo comportamento para μ ≤ d. Para μ = 2,5d e d = 0,2, para a 14R.
- **Retomada.** Aqui ela ajuda: colônias íntegras substituem as degradadas. Com d = 0,05 e μ = 2,5d, I sobe de 0,75 para 0,98.

## 6. Limitações

- Defeitos reais teriam muitos tamanhos ao mesmo tempo. Se os pequenos forem mais frequentes que graves, eles se acumulam mesmo quando os grandes são eliminados. **Este é o ponto mais fraco do resultado positivo.**
- Sem mutações reparadoras, uma frente finita acaba perdendo a classe intacta por acaso, ainda que muito devagar. “Indefinidamente” não está demonstrado.
- A seleção supõe que a perda reduz o sucesso na hora. Perdas silenciosas, que só aparecem depois, escapariam dela.
- A duplicação de largura foi testada só em ambiente uniforme, diferente do que o ciclo 2 previa.
- A variante “retomada com melhor alvo” em ambiente uniforme foi descartada: a sonda insistia no próprio descendente, um artefato do código.
- Não há dado empírico para μ, d, δ, ρ ou G. \[I\]

## 7. Atualização do modelo

| Item | Situação |
| --- | --- |
| Catástrofe de erros é inevitável | Rejeitada como lei geral: depende de não haver seleção eficaz nem reparo |
| Catástrofe de erros com perda uniforme e sem reparo | Confirmada |
| Existe perda crítica maior que zero | Sustentada para defeitos raros, perto de μ = d |
| Expansão exige adaptação | Condicional: necessária se o ambiente deriva com a distância |
| Adaptação preservada na frente (H1) | Reforçada com deriva; continua frágil com média estável e alvos informados |

Pelos critérios fixados no ciclo 2, o resultado se divide: **degradável** com perda uniforme, **sustentável** com defeitos raros e graves.

## 8. Próximo passo

Testar um espectro contínuo de defeitos, com perdas silenciosas e reparo. É o teste que pode derrubar o resultado positivo deste ciclo.

**Critérios fixados agora:**

- O resultado positivo é **rejeitado** se, para distribuições em que defeitos pequenos predominam, a integridade cair sem estabilizar com qualquer taxa total acima de zero e sem reparo.
- O reparo é **necessário** se só as versões com ρ > 0 estabilizarem.
- O reparo dependente é **suficiente** se estabilizar mesmo com perdas silenciosas. Se não, a exigência passa a ser uma referência externa intacta.

Depois disso, o modelo local terá maturidade para a escala galáctica, com movimento estelar.
