# Documentação do projeto: Clash Royale AI Agent

Aqui registro o que fiz em cada etapa do projeto, por que fiz e o que aprendi. Cada parte aparece como planejada, em desenvolvimento ou concluída.

## Decisões de arquitetura

Registro cada decisão de arquitetura como um ADR (Architecture Decision Record), com o contexto, as opções que considerei, o que decidi, o motivo e as consequências.

### ADR-001: Revisão do roadmap (10/11/2026)

**Contexto:** O roadmap original tinha 15 etapas, sem ordem nem dependências claras entre elas, e deixava de fora conceitos de que as fases de IA precisam.

**Opções consideradas:**
- Manter o roadmap original.
- Reorganizar em fases, com as dependências explícitas.

**Decisão:** Reorganizei o roadmap em cinco fases: Fundação, Simulador, Agentes clássicos, Aprendizado e Mundo real.

**Por que escolhi:** Na lista antiga, a simulação de partidas vinha depois dos agentes, só que um agente precisa do simulador para jogar. Também faltavam o loop em ticks e a separação entre estado e observação, e se eu mantivesse a lista ia descobrir essas lacunas no meio do caminho. O MCTS saiu do centro porque foi pensado para jogos de turno com informação completa, e no Clash Royale os dois jogadores agem ao mesmo tempo e um não vê a mão do outro. Agora cada fase depende da anterior e termina com algo que funciona e dá para testar.

**Consequências:** Entraram no roadmap o loop de simulação em ticks, a separação entre estado, observação e ação, a interface no padrão Gymnasium e a avaliação por taxa de vitória. O MCTS virou uma etapa de estudo.

### ADR-002: Representação do tempo e do elixir (07/12/2026)

**Contexto:** O jogo é contínuo, mas o simulador avança em passos, e preciso escolher em que tipo de número guardar o tempo e o elixir. Números `float` têm erro de arredondamento (`0.1 + 0.2 == 0.3` dá `False`), e esse erro se acumula a cada passo.

**Opções consideradas:**
- Tempo em segundos e elixir em `float`.
- Tudo em inteiros, com o tempo contado em ticks de duração fixa.
- Tempo em ticks e elixir em `float`.

**Decisão:** Tudo em inteiros. O tempo é contado em ticks (20 por segundo) e o elixir é guardado como inteiro, numa unidade menor que 1 elixir.

**Por que escolhi:** Sem erro de arredondamento, a mesma partida com a mesma seed (ADR-005) sempre termina igual. Com isso consigo testar o código, comparar agentes de forma justa e reproduzir bugs nas próximas fases. Com `float` puro, duas simulações iguais podem terminar diferentes por causa do erro acumulado. O híbrido também não resolve: o elixir muda a cada tick, então o erro voltaria nele.

**Consequências:** Para mostrar os valores na tela, preciso converter ticks em segundos e unidades em elixir. Os ticks por segundo e a escala do elixir ficam em constantes; a escala exata do elixir será definida na Etapa 3, junto com a regeneração.

### ADR-003: Representação das posições na arena (07/12/2026)

**Contexto:** As tropas avançam frações de tile a cada tick e têm alcances fracionados, mas as cartas são posicionadas no centro de um tile.

**Opções consideradas:**
- Grade de tiles inteiros.
- Posição contínua em `float`.
- Inteiros numa unidade menor que o tile.

**Decisão:** Posições em inteiros, com 1 tile = 1000 unidades. A origem (0, 0) fica no canto inferior esquerdo, do lado do jogador, com o `y` crescendo em direção ao adversário.

**Por que escolhi:** Combina com o ADR-002: a posição fica tão precisa quanto uma coordenada contínua e continua determinística, porque é inteira. Com a grade de tiles inteiros, uma tropa só poderia ficar parada ou pular um tile inteiro, e um alcance de 1,2 tile não teria como ser representado, o que deixaria o combate da Fase 2 pouco fiel ao jogo. Já o `float` traria de volta o erro de arredondamento que o ADR-002 evita, porque a posição muda a cada tick.

**Consequências:** Posicionar uma carta no centro de um tile vira um arredondamento. Os pontos onde o agente pode jogar cartas serão decididos à parte, no formato de ação (Fase 2).

### ADR-004: Cópia do estado (07/12/2026)

**Contexto:** Na Fase 3, o MCTS vai copiar o estado milhares de vezes para simular jogadas sem alterar a partida real. Em Python, `=` não copia objetos: duas variáveis podem apontar para a mesma lista, e alterar a "cópia" muda o original sem dar erro nenhum.

**Opções consideradas:**
- Estado mutável, com `copy.deepcopy` onde precisar.
- Estado imutável.
- Estado mutável, com um método `clone()` como único ponto de cópia.

**Decisão:** Estado mutável com `clone()`, que no começo usa `deepcopy` por dentro.

**Por que escolhi:** O código continua simples e toda cópia passa por um lugar só. Com `deepcopy` espalhado pelo código, bastaria esquecer a cópia em um ponto para a simulação alterar a partida real sem dar erro. O estado imutável, em Python, obrigaria a recriar o estado inteiro a cada pequena alteração: o motor de combate ficaria verboso e mais lento, e seria uma escolha difícil de desfazer depois.

**Consequências:** Se a cópia ficar lenta na Fase 3, otimizo só o `clone()`. Um teste vai garantir que alterar a cópia não altera o original.

### ADR-005: Aleatoriedade (07/12/2026)

**Contexto:** A ordem inicial do deck é sorteada e, depois disso, o ciclo de cartas é fixo. Os agentes também vão sortear coisas nas próximas fases, e para repetir uma partida preciso de uma seed confiável.

**Opções consideradas:**
- Gerador global do Python (`random.seed`).
- Gerador próprio do simulador (`random.Random(seed)`).
- Gerador guardado dentro do `GameState`.

**Decisão:** Gerador próprio do simulador, criado a partir de uma seed. O `GameState` guarda só o resultado dos sorteios.

**Por que escolhi:** O gerador global é compartilhado pelo programa inteiro: cada sorteio de um agente consome um número da mesma sequência, e a mesma seed geraria partidas diferentes dependendo do agente. Guardar o gerador dentro do `GameState` também não serve, porque o agente que clonasse o estado para simular o futuro levaria o gerador junto e conseguiria prever sorteios que no jogo real não teria como saber, o que é trapaça.

**Consequências:** Nas fases 3 e 4, a mesma seed gera a mesma partida, não importa o que os agentes sorteiem. Como a cópia do estado não leva o gerador junto, um agente que simula o futuro não consegue prever sorteios. Na Etapa 1, o `GameState` não usa `random`.

## Etapa 1: GameState (em desenvolvimento)

### Ambiente

- Python 3.12, instalado via Homebrew. O Python do sistema (3.9.6) está fora de suporte e não tem recursos que o projeto vai usar, como a escrita de tipos `int | None`.
- Ambiente virtual em `.venv`, ignorado pelo Git.
- pytest 9.2.0, registrado no `requirements.txt`.

Para preparar o ambiente:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```