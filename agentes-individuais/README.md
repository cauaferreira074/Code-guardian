# Versões individuais dos agentes

O projeto tem um workflow principal com os 8 agentes: [`Code guardian ai (Versão final).json`](<../Estrutura_principal/Code guardian ai (Versão final).json>). É ele que gera o relatório final.

**Por que uma máquina só:** nem todos os integrantes têm um computador capaz de rodar um modelo de IA local. Por isso a equipe reuniu os 8 agentes em uma única máquina. Parte do grupo também montou seu agente separado, alguns em computadores da faculdade. Esses workflows ficam aqui.

| Agente | Integrante | Workflow individual | No workflow principal |
|---|---|---|---|
| Quality Orchestrator | Toda a equipe | - | ✅ |
| Test Strategist | Cauã | - | ✅ |
| Requirements Reviewer | Estevão | [`requirements-reviewer.json`](requirements-reviewer.json) | ✅ |
| Architecture Inspector | Estevão | - | ✅ |
| Code Practices Advisor | Arthur | [`code-practices-advisor.json`](code-practices-advisor.json) | ✅ |
| DevOps Engineer | Joaquim | [`devops-engineer.json`](devops-engineer.json) | ✅ |
| Security Analyst | Micael | [`security-analyst/`](security-analyst) | ✅ |
| Metrics & Reporting Agent | Abraão | [`metrics-reporting-agent/`](metrics-reporting-agent) | ✅ |

## Diferença entre as versões

| | Individual | Workflow principal |
|---|---|---|
| Uso | Conversar com um agente de cada vez | Analisar o projeto com a equipe completa |
| Entrada | Mensagem do chat | Briefing e plano do Quality Orchestrator |
| Resposta | Texto | JSON, que vira indicadores e relatório |

Os prompts também são diferentes. Para a entrega, valem os do workflow principal.

## Ajustes feitos nos arquivos recebidos

O texto original das instruções de cada agente (System Message) foi mantido inteiro. As mudanças foram:

- **Nos quatro:** nome do workflow, personalidade igual à do workflow principal no início do prompt e remoção da referência às credenciais de cada máquina.
- **Requirements Reviewer:** regra de não gerar código, que faltava, e correção do nome do agente.
- **DevOps Engineer:** modelo trocado de `gpt-5-mini` para `meta-llama-3.1-8b-instruct`, o mesmo do workflow principal.
- **Metrics & Reporting Agent:** o cálculo da média passou para antes da IA, como o README do agente descreve. No arquivo recebido, a média era calculada depois e não entrava no relatório. O gatilho virou manual e a temperatura, 0.2, também como no README.

Para rodar, importe o arquivo no n8n e selecione a credencial do LM Studio no nó **OpenAI Chat Model**. O Code Practices Advisor usa o modelo `google/gemma-4-e4b`. Para usar outro, troque o nome nesse nó.
