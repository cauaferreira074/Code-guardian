# Curiosidades

Respostas baseadas na execução registrada no [log](evidencias/log-execucao.md) e nos [testes anteriores](Estrutura_principal/RELATORIO_TESTES.md.MD). Os códigos, como REQ-03, identificam as ocorrências de cada agente.

## 1. Como o papel e a personalidade do seu agente influenciaram as decisões finais?

| Agente | Personalidade | Influência no resultado |
|---|---|---|
| **Quality Orchestrator** (Rafael Martins) | Imparcial, não aceita conclusões sem evidências | Escreveu "Nome não informado" em vez de inventar um nome, e o relatório final manteve isso |
| **Requirements Reviewer** (Beatriz Almeida) | Questionadora, defende requisitos verificáveis | Cobrou critérios de aceitação do MVP (REQ-03), que virou a prioridade nº 1 |
| **Architecture Inspector** (Helena Martins) | Valoriza a simplicidade | Pediu para definir a API e o modelo de dados antes de programar, sem propor uma arquitetura complexa para 3 pessoas |
| **Code Practices Advisor** (Lucas Ferreira) | Disciplinado, valoriza a clareza | Levou as convenções de código (COD-01) para a proposta final |
| **Test Strategist** (Mariana Costa) | "Qualidade não se presume, qualidade se comprova" | Fez 2 das 4 ocorrências críticas (TST-02 e TST-04), que ficaram em 2º e 3º lugar nas prioridades |
| **DevOps Engineer** (André Oliveira) | Preventivo, valoriza a recuperação | Colocou pipeline e backup na proposta final, e a guarda de segredos (DEV-02) em 4º lugar |
| **Security Analyst** (Rafael Duarte) | Pensa como atacante para proteger como defensor | Trouxe hash de senhas, injeção de SQL e XSS, que formam a parte de segurança da proposta |
| **Metrics & Reporting Agent** (Eduardo Mendes) | Não manipula indicadores | Copiou os totais como foram calculados e não declarou o projeto "aprovado" |

## 2. Houve conflitos entre os agentes? Como o orquestrador poderia resolvê-los?

Não houve discussão direta, porque os especialistas trabalham em paralelo e não leem as respostas dos colegas. Mas as respostas divergiram:

| Divergência | Como o orquestrador poderia resolver |
|---|---|
| **Três agentes falaram do acesso às tarefas e deram níveis e classificações diferentes.** REQ-01: ALTO, confirmado. ARC-04: ALTO, não verificado. TST-02: CRÍTICO, risco potencial. O Security Analyst, responsável pelo tema, não o citou | Escolher um agente responsável pelo tema, juntar os três itens em um e manter os IDs de origem |
| **Mesma probabilidade e mesmo impacto, níveis diferentes.** Com probabilidade média e impacto alto, o DevOps deu CRÍTICO (DEV-02) e o Security deu ALTO (SEC-02) | Usar uma única tabela de risco e calcular o nível por código |
| **O que o cliente disse que não tem e o que ele não informou foram misturados.** O cliente disse que não tem backup, mas o DevOps escreveu que o briefing "não menciona" o assunto (DEV-03) | Separar no plano "o cliente disse que não tem" de "o cliente não informou" |

A solução mais completa é uma **segunda rodada**: o orquestrador lê as respostas, devolve cada divergência aos agentes envolvidos e toma a decisão final.

## 3. Quais seriam os riscos se um agente estivesse mal configurado?

| Agente | Risco com um prompt mal escrito | O que vimos na prática |
|---|---|---|
| **Quality Orchestrator** | Um erro no plano chega aos 6 especialistas | Colocou em "Informações ausentes" o que o cliente disse que não tem, e o erro passou adiante |
| **Requirements Reviewer** | Inventar requisitos e fazer a equipe construir o que o cliente não pediu | Marcou a falta de regras para a equipe como problema confirmado (REQ-01), mas o briefing só não trata do assunto |
| **Architecture Inspector** | Propor uma arquitetura cara e complexa para uma equipe pequena | Em ARC-03, apontou o prazo curto como risco, mas recomendou avaliar mais funcionalidades no futuro, o que não resolve o prazo |
| **Code Practices Advisor** | Criticar um código que não existe ou tratar gosto pessoal como erro | Tratou "injeção de dependências", que é uma técnica de organização do código, como risco (COD-04) |
| **Test Strategist** | Dizer que testes foram feitos ou aprovados sem prova | Para o isolamento das tarefas (TST-02), sugeriu "chaves de criptografia ou tokens de autenticação" em vez de um teste |
| **DevOps Engineer** | Supor que existe pipeline ou backup e deixar o sistema sem recuperação | Deu nível CRÍTICO a um risco de probabilidade média (DEV-02), contra a regra do prompt |
| **Security Analyst** | Dar alarme falso ou deixar passar uma falha grave | Afirmou "Senha sem hash" como falha confirmada, mas o briefing não fala disso. Também deu ALTO onde a regra manda CRÍTICO, e nenhum item de segurança entrou nas 6 prioridades |
| **Metrics & Reporting Agent** | Entregar um relatório com números errados, levando a decisões erradas | Informou 15 riscos ALTOS e 5 MÉDIOS, mas listou só 12 e 2 |

**Exemplos dos testes individuais:**
- **Metrics & Reporting Agent:** sem regras claras, o agente informou a média 6,8 em vez de 6,5 e traduziu "Security Analyst" como "Analista de Valores Mobiliários". O caso está no [README do agente](agentes-individuais/metrics-reporting-agent/README.md).
- **Security Analyst:** num teste com um modelo menor, o prompt proibia escrever código. Mesmo assim, o agente escreveu um "código corrigido" que repetia a injeção de SQL. O caso está em [resultado dos testes](agentes-individuais/security-analyst/teste/RESULTADOS.md).

## 4. Que melhorias você faria ou fez para aprimorar a coordenação multiagente?

**O que fizemos:**
- **Uma máquina para todos:** nem todos tinham um computador capaz de rodar a IA local, então reunimos os 8 agentes em um só workflow.
- **Resposta padronizada:** os especialistas respondem em JSON, com IDs próprios (REQ, ARC, COD, TST, DEV, SEC).
- **Contas feitas por código:** os totais e as prioridades não dependem da IA.
- **Limite de assunto:** cada prompt diz o que é da área do agente e o que é dos colegas.
- **Tolerância a falhas:** se um especialista falha, o sistema tenta de novo e depois segue com os outros.

**O que faríamos:**
- **Segunda rodada de conversa** para os agentes discutirem as divergências.
- **Nível de risco calculado por código**, a partir da probabilidade e do impacto.
- **Conferência automática do relatório**, para garantir que todos os IDs contados apareçam na lista.
- **Prompts genéricos:** hoje alguns citam React e "ainda não existe código", o que só serve para este briefing.
