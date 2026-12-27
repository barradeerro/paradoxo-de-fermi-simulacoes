# Sondas autorreplicantes: ciclo 2, competição na frente

Dec 21, 2026

**A hipótese espacial é condicional.** Adaptativos permanecem na frente quando o ambiente é severo ou a adaptação é barata, mas perdem se as sondas escolhem bem os alvos. As paradas da expansão observadas desaparecem quando o domínio alarga. Nenhum parâmetro tem base empírica: o que se aproveita são as formas e as comparações.

## 1. Pergunta

Especialistas mais rápidos eliminam os adaptativos da frente antes de o ambiente mudar? Se eliminam, a expansão para?

## 2. Hipóteses

- **H1:** a adaptação é preservada na frente.
- **H2:** especialistas podem interromper a expansão.
- **Previsão registrada antes de rodar:** manchas longas eliminam os adaptativos, e a expansão para na primeira transição severa. Retomar sistemas ocupados aliviaria o problema.

**Premissas:** não há degradação (I = 1) e o conhecimento é pleno (K = 1), o que favorece os adaptativos. O tempo de viagem e o movimento estelar são ignorados. As duas linhagens partem do mesmo projeto, ajustado à média ambiental da origem.

## 3. Método

Cada colônia faz M tentativas sobre sistemas livres dentro do alcance R. O sucesso segue a fórmula do modelo mínimo. O adaptativo corrige 80% do desajuste (u = 0,8) e paga o fator exp(−cu). O especialista tem u = 0.

| Parâmetro | Valor de base |
| --- | --- |
| Tentativas por colônia, M | 8 (também 4) |
| Sucesso máximo, p₀ | 0,5 |
| Vizinhos no alcance, z | 40 (também 20) |
| Custo c | 0; 0,1; 0,2; 0,3; 0,5 |
| Tamanho das manchas ℓ/R | 0; 0,5; 1; 2; 4; 8 |
| Severidade s = σ²/ω² | 0,5; 1; 2; 4; 8 |
| Comprimento | 10 manchas (também 20 e 40) |
| Largura | 8R (também 4R, 12R, 16R e 24R) |

Foram cerca de 87 mil simulações, em geral 100 por ponto. A incerteza de 95% chega a ±10 pontos percentuais por ponto.

**Validação.** Na rede cúbica, o cruzamento muda entre p = 0,31 e 0,33 (limiar conhecido: 0,312). Na rede aleatória com z = 40, muda perto de 0,07 (previsto: 0,068). Com ambiente correlacionado, sobe para cerca de 0,11 a 0,13. A primeira validação acusou um indicador de rede invertido, corrigido antes das varreduras.

## 4. Resultados

### Persistência dos adaptativos

Porcentagem das execuções que cruza 10 manchas com pelo menos um adaptativo na frente, para largura 8R e M = 8:

| ℓ/R | Custo c | s = 0,5 | s = 1 | s = 2 | s = 4 | s = 8 |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 0,2 | 92 | 99 | 100 | 100 | 100 |
| 2 | 0,3 | 41 | 86 | 99 | 100 | 100 |
| 2 | 0,5 | 3 | 12 | 63 | 95 | 100 |
| 8 | 0,2 | 56 | 76 | 94 | 99 | 100 |
| 8 | 0,3 | 32 | 52 | 75 | 91 | 99 |
| 8 | 0,5 | 14 | 26 | 45 | 68 | 81 |

Dos 60 pontos com c > 0 e ℓ > R, 48 ficam acima de 50% e 1 fica abaixo de 5%. **Adaptar compensa em ambientes severos e é eliminado em ambientes brandos e caros.** Isso concorda com a condição da Etapa 1, que compara severidade e custo.

### Paradas da expansão

Com ℓ = 8R, s = 2 e c = 0,5, 67% das populações mistas cruzam 10 manchas, contra 100% dos adaptativos sozinhos. Especialistas de fato bloqueiam o caminho nesse canal. Mas o efeito depende da largura:

| Largura | População mista cruza | Mista cruza com adaptativos na frente | Só especialistas cruzam |
| --- | --- | --- | --- |
| 4R | 44% | 33% | 12% |
| 8R | 68% | 39% | 33% |
| 12R | 87% | 40% | 60% |
| 24R | 98% | 5% | 98% |

São 200 execuções por linha, e 60 na de 24R. **Em canal largo, a expansão contorna as manchas hostis, e nem precisa de adaptação.** Os especialistas seguem corredores compatíveis com o projeto original.

## 5. Tentativas de refutação

Persistência dos adaptativos, em %, ao mudar uma regra por vez:

| Variante | ℓ=2 s=2 c=0,2 | ℓ=2 s=2 c=0,5 | ℓ=2 s=8 c=0,5 | ℓ=8 s=2 c=0,2 | ℓ=8 s=8 c=0,5 |
| --- | --- | --- | --- | --- | --- |
| Base | 100 | 63 | 100 | 94 | 81 |
| Adaptativos raros (5% no início) | 98 | 24 | 100 | 66 | 63 |
| Correção menor (u = 0,4) | 99 | 99 | 100 | 99 | 99 |
| Domínio de 40 manchas | 100 | 59 | 100 | 94 | 83 |
| Largura 16R | 100 | 44 | 100 | 86 | 74 |
| Retomada de sistemas ocupados | 15 | 4 | 52 | 54 | 70 |
| Escolha do melhor alvo | 11 | 4 | 13 | 57 | 65 |

- **A escolha informada é o contraexemplo mais sério.** Uma sonda com telescópio escolheria alvos compatíveis. Assim o especialista desperdiça menos tentativas e vence. Com largura 16R, ℓ = 2R, s = 2 e c = 0,2, a persistência cai a zero em 60 execuções.
- **Retomar piora, ao contrário do previsto.** O ocupante mais ajustado vence cada sistema, e localmente ele costuma ser um especialista.
- **Adaptar menos rende mais:** u = 0,4 supera 0,8, porque o custo cai junto.

## 6. Limitações

- O ambiente flutua em torno de uma média fixa. Isso garante corredores para o projeto original e favorece os especialistas em domínios largos. Se o ambiente mudar de forma sistemática com a distância, o resultado pode se inverter.
- Sem degradação, adaptativos sozinhos cruzaram em todos os pontos testados. É consequência das premissas, não evidência de viabilidade.
- A largura 24R foi testada em uma só combinação de parâmetros.
- Uma frente conta como adaptativa com um único adaptativo na última camada, critério generoso.
- Não medi expansão intermitente nem velocidade em anos.

## 7. Atualização do modelo

| Item | Situação |
| --- | --- |
| H1, adaptação preservada na frente | Condicional: vale com ambiente severo ou custo baixo e alvos escolhidos ao acaso |
| H2, especialistas interrompem a expansão | Não sustentada neste modelo: ocorre em canal estreito e some no largo |
| Minha previsão | Errada em dois pontos: manchas longas não bastam para eliminar adaptativos, e a retomada os prejudica |
| “Expansão exige adaptação” | Rejeitada para ambientes com média estável |

Pelo critério fixado antes, a sustentação exigia uma região que não encolhesse com o tamanho do domínio. Nos pontos marginais ela encolhe com a largura. Por isso o veredito é condicional, apesar dos 48 pontos favoráveis.

## 8. Próximo passo

Incluir a degradação gradual (I e K variáveis) em domínio largo, com escolha informada de alvos. A questão é se a seleção entre linhagens compensa a perda por cópia prevista por [Kowald (2015)](https://arxiv.org/pdf/1605.02169).

**Critérios fixados agora:**

- A expansão é **degradável** se a integridade média na frente cair em todo o percurso, sem estabilizar, para qualquer perda por cópia acima de zero.
- Ela é **sustentável** se houver uma perda crítica maior que zero abaixo da qual a integridade estabiliza, e se esse valor não diminuir ao dobrar largura e comprimento.

Em paralelo, um gradiente ambiental sistemático testará se os corredores dos especialistas são artefato da média estável.
