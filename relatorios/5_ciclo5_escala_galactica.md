# Sondas autorreplicantes: ciclo 5, escala galáctica

Dec 21, 2026

**O movimento das estrelas transforma a barreira de distância em exigência de duração.** Abaixo do limiar de percolação, a expansão continua se cada colônia seguir capaz de lançar sondas por 1 a 3 vezes o tempo de encontro entre sistemas viáveis. Para sondas de 10 anos-luz de alcance e 1 sistema viável em cada 10, isso dá de 25 mil a 310 mil anos.

## 1. Pergunta

O movimento estelar remove os bloqueios de conectividade ou só os adia, quando as colônias têm vida finita?

## 2. Hipóteses

Uma colônia isolada só se reproduz se um sistema viável novo passar ao seu alcance durante a vida dela. O tempo médio de encontro é:

```latex
t_e = \frac{1}{\rho_v\,\pi d^2\,\bar v_{rel}}
```

Aqui, ρ\_v é a densidade de sistemas viáveis, d o alcance e v\_rel a velocidade relativa média.

**Previsão registrada antes de rodar:** a vida mínima fica perto de t\_e e cai a zero acima do limiar de percolação.

## 3. Método

As estrelas se movem em linha reta com velocidades maxwellianas, em caixa periódica com milhares de sistemas viáveis. As colônias começam em uma faixa central, lançam sondas para vizinhos viáveis no alcance e param ao fim da vida T. Foram cerca de 8.800 simulações, em geral 20 por ponto.

Três destinos para o sistema após o fim da colônia:

- **Recolonizável:** pode ser ocupado de novo imediatamente.
- **Com descanso:** só depois de três vidas de colônia.
- **Esgotado:** nunca mais.

A conversão para anos usa 0,081 sistema por parsec cúbico, da [amostra de 10 parsecs](https://web3.arxiv.org/pdf/2104.14972v2), e velocidade quadrática média de 30 km/s, como em [Carroll-Nellenback et al. (2019)](https://ar5iv.labs.arxiv.org/html/1902.04450). A velocidade relativa média fica em 39 km/s.

**Verificação:** com as estrelas paradas, a expansão falha com 2,5 vizinhos viáveis e atravessa com 3,2. O limiar conhecido é 2,7.

## 4. Resultados

### Vida mínima, em tempos de encontro

z é o número médio de vizinhos viáveis no alcance. O valor é a vida em que metade das execuções atravessa a caixa.

| z | Recolonizável | Com descanso | Esgotado |
| --- | --- | --- | --- |
| 0,03 | 0,9 | 1,0 | 1,1 |
| 0,1 | 0,9 | 1,2 | 1,7 |
| 0,3 | 0,9 | 1,4 | 2,5 |
| 1 | 0,2 | 1,6 | 3,0 |
| 2 | menor que 0,15 | 0,9 | 1,1 |
| 3 ou mais | menor que 0,15 | cerca de 0,2 | cerca de 0,2 |

**A previsão acertou para sistemas recolonizáveis e muito esparsos, mas subestimou o caso esgotado em até 3 vezes.** Perto de z = 1, a colônia reencontra vizinhos já gastos, e parte dos encontros é inútil.

Acima do limiar, a vida mínima não é zero: passa a depender do intervalo entre lançamentos.

### Vida mínima, em anos

| Alcance (anos-luz) | Fração viável | Recolonizável | Esgotado |
| --- | --- | --- | --- |
| 5 | 100% | 7 mil | 100 mil |
| 5 | 10% | 390 mil | 760 mil |
| 7 | 10% | 180 mil | 540 mil |
| 10 | 100% | poucos mil | poucos mil |
| 10 | 10% | 25 mil | 310 mil |
| 10 | 1% | 970 mil | 1,7 milhão |
| 15 | 10% | poucos mil | 11 mil |
| 15 | 1% | 400 mil | 1,2 milhão |
| 20 | 1% | 96 mil | 760 mil |

Os valores são interpolados entre os pontos simulados. O que conta é a ordem de grandeza. \[X\]

### Velocidade da frente

Abaixo do limiar, a frente avança a cerca de 0,2 a 1,3 vez a velocidade relativa das estrelas. A essa velocidade, atravessar 100 mil anos-luz leva da ordem de 1 a 4 bilhões de anos, menos que a idade da galáxia. \[X\]

## 5. Tentativas de refutação

- **Vida aleatória em vez de fixa:** exige vida média um pouco menor, de 0,8 a 2,4 tempos de encontro no caso esgotado.
- **Lançamentos lentos ou pouco confiáveis:** pioram muito. Com alcance de 10 anos-luz e um lançamento a cada 77 mil anos, a vida mínima dobra em z = 0,03 e passa de 4 tempos de encontro em z = 1.
- **Caixa com o dobro do tamanho:** em z = 0,1, o limiar foi 1,67, contra 1,65. O teste em z = 1 não terminou no tempo disponível.

A varredura do caso recolonizável também parou em z = 3, já acima do limiar.

## 6. Comparação com a literatura

Carroll-Nellenback e colaboradores já tinham obtido, para sistemas recolonizáveis, que a ocupação só persiste se a vida da colônia superar o período efetivo de lançamento, que inclui a espera por encontros. **Meu resultado reproduz essa condição, não a descobre.** O que este ciclo acrescenta é o caso de sistemas esgotados e a ligação com a degradação.

## 7. Ligação com a degradação

No regime esparso, a colônia passa quase toda a vida esperando. A capacidade de lançar sondas fica ociosa por dezenas de milhares a milhões de anos e é exigida só quando um vizinho se aproxima.

O ciclo 4 mostrou que capacidades ociosas são as que a seleção não protege. **O movimento estelar resolve a distância, mas cobra a conta na memória.** Isso é uma inferência entre dois modelos separados, ainda não simulada em conjunto. \[S\]

## 8. Limitações

- As trajetórias retas só valem por algumas dezenas de milhões de anos. A rotação diferencial e as órbitas das estrelas ficaram de fora, e a mistura adicional tenderia a ajudar a expansão.
- A densidade local foi usada para a galáxia toda. Ela é maior no centro e menor na borda.
- O tempo de viagem foi ignorado, o que só é razoável para sondas muito mais rápidas que as estrelas.
- Os resultados com 5 anos-luz e fração de 1% ficaram fora da faixa simulada e foram omitidos.
- Não há dado empírico sobre a fração viável nem sobre a duração de uma colônia. \[I\]

## 9. Atualização do modelo

| Item | Situação |
| --- | --- |
| Barreira de percolação | Temporária, se a colônia durar de 1 a 3 tempos de encontro |
| Vida mínima igual ao tempo de encontro | Válida só com sistemas recolonizáveis ou muito esparsos |
| Alcance curto impede a expansão | Rejeitada como limite absoluto; vira exigência de duração |
| Requisito central da classe expansiva | Durabilidade: manter a capacidade de lançamento por 10 mil a 1 milhão de anos, conforme o alcance |

Pelos critérios fixados no ciclo 4, as barreiras são **temporárias**: existe vida finita que as supera. Com sistemas esgotados, porém, uma vida igual ao tempo de encontro quase nunca basta.

## 10. Próximo passo

Consequências para o paradoxo de Fermi e síntese final. As quatro perguntas do programa serão respondidas em separado: surgir, iniciar, manter e deixar vestígios. O texto distinguirá o que é robusto entre modelos do que depende de parâmetros arbitrários.
