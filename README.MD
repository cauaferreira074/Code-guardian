# 🛡️ CodeGuardian AI

Sistema multiagente de garantia de qualidade de software, feito no n8n com IA local. O cliente descreve um sistema em planejamento, 8 agentes analisam a ideia e entregam um relatório com riscos, prioridades e uma proposta de software. Os agentes não geram código.

## 📦 Entrega

| Item pedido | Onde está |
|---|---|
| 1. Documentação dos agentes | [`PERSONALIDADES.md`](PERSONALIDADES.md), [`AGENTES_DOC.MD`](AGENTES_DOC.MD) e [`INSTRUÇÕES.MD`](INSTRUÇÕES.MD) (montagem do workflow) |
| 2. Prompts utilizados | Pasta de cada agente, na tabela abaixo |
| 3. Input inicial | [`INPUT-INICIAL.md`](INPUT-INICIAL.md) |
| 4. Roteiro das interações | [`ROTEIRO-INTERACOES.md`](ROTEIRO-INTERACOES.md) |
| 5. Evidências de funcionamento | [Execução com prints](evidencias/execucao-com-prints.md), [relatório final](evidencias/relatorio-final.md), [log da execução](evidencias/log-execucao.md), [relatório de testes](Estrutura_principal/RELATORIO_TESTES.md.MD) e [prints do Security Analyst individual](agentes-individuais/security-analyst/README.md#7-evidências-de-funcionamento) |
| 6. Curiosidades | [`CURIOSIDADES.md`](CURIOSIDADES.md) |

## 👥 Agentes

| Agente | Persona | Função | Integrante |
|---|---|---|---|
| [Quality Orchestrator](Orchestrator) | Rafael Martins | Cria o plano e distribui as missões | Toda a equipe |
| [Requirements Reviewer](<Requirements Reviewer>) | Beatriz Almeida | Analisa os requisitos | Estevão |
| [Architecture Inspector](<Architecture Inspector>) | Helena Martins | Avalia a arquitetura | Estevão |
| [Code Practices Advisor](<Code Practices Advisor>) | Lucas Ferreira | Recomenda padrões de código | Arthur |
| [Test Strategist](<Test Strategist>) | Mariana Costa | Define a estratégia de testes | Cauã |
| [DevOps Engineer](<DevOps Engineer>) | André Oliveira | Cuida de CI/CD, backup e operação | Joaquim |
| [Security Analyst](<Security Analyst>) | Rafael Duarte | Identifica riscos de segurança | Micael |
| [Metrics & Reporting Agent](<Metrics & Reporting Agent>) | Eduardo Mendes | Escreve o relatório final | Abraão |

Os 8 agentes rodam juntos em uma única máquina, porque nem todos os integrantes têm um computador capaz de rodar um modelo de IA local. Os agentes que também foram montados separados estão em [`agentes-individuais/`](agentes-individuais).

## 🔄 Como funciona

1. O cliente envia o briefing pelo chat.
2. O Quality Orchestrator cria o plano.
3. Os 6 especialistas analisam o briefing, cada um na sua área.
4. Um nó de código junta as respostas e calcula os indicadores.
5. O Metrics & Reporting Agent escreve o relatório final.

## ▶️ Como rodar

1. No LM Studio, carregue o modelo `meta-llama-3.1-8b-instruct` e ligue o servidor local.
2. No n8n, importe [`Code guardian ai (Versão final).json`](<Estrutura_principal/Code guardian ai (Versão final).json>).
3. Crie a credencial OpenAI com a Base URL `http://127.0.0.1:1234/v1`. A API Key pode ser qualquer texto, como `lm-studio`.
4. Selecione a credencial nos 8 nós de modelo, abra o chat e envie o [briefing](INPUT-INICIAL.md).

O passo a passo completo está em [`INSTRUÇÕES.MD`](INSTRUÇÕES.MD).

## 📁 Outras pastas

- [`Estrutura_principal/`](Estrutura_principal): workflow final, primeira versão do orquestrador e relatório de testes.
- [`agentes-individuais/`](agentes-individuais): workflows de cada agente separado.
- [`screenshots/`](screenshots): print da primeira versão do workflow.
