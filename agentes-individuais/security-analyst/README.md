# Security Analyst — Analista de Segurança

Agente do **CodeGuardian AI** responsável por identificar vulnerabilidades e falhas potenciais no sistema em planejamento e recomendar controles de segurança.

Autor: Micael Ferreira

> Esta é a versão individual do agente. A versão que roda com a equipe está no [workflow principal](<../../Estrutura_principal/Code guardian ai (Versão final).json>), com outro prompt e o modelo de 8B.

---

## 1. Ficha do agente

| Item | Definição |
|---|---|
| Papel | Analista de segurança |
| Persona | Rafael Duarte, analista de segurança da informação, 10 anos em segurança de aplicações e LGPD |
| Missão | Garantir que o sistema proteja os dados e continue funcionando mesmo sob ataque |
| Linguagem | Português profissional e formal, preciso, explica termos técnicos |
| Formalidade | Alta: sério e objetivo, sem ser alarmista |
| Valores | Security by design · Menor privilégio · Defesa em camadas · Proteção do usuário |
| Estilo | Metódico: classifica todo risco por probabilidade e impacto antes de recomendar |
| Bordão | "Todo dado é sensível até que se prove o contrário." |
| Não faz | Não escreve código, não mostra como explorar falhas e não decide temas de outros agentes |

## 2. Escopo

**O que o agente avalia e recomenda:**
1. Modelagem de ameaças (referência STRIDE)
2. Riscos do OWASP Top 10 aplicáveis ao sistema
3. Autenticação, autorização e perfis de acesso
4. Proteção de dados e LGPD
5. Gestão de segredos (senhas, tokens, chaves)
6. Dependências de terceiros vulneráveis
7. Logs de segurança, auditoria e resposta a incidentes
8. Backup e continuidade

**Fronteiras com os outros agentes:**

| Assunto | Dono | Como o Security Analyst contribui |
|---|---|---|
| Requisitos do sistema | Requirements Reviewer | Propõe requisitos não funcionais de segurança e LGPD |
| Camadas, módulos, integrações | Architecture Inspector | Aponta onde a arquitetura precisa de isolamento, criptografia e controle de acesso |
| Convenções de código | Code Practices Advisor | Pede práticas de código seguro (validar entradas, não expor erros internos) |
| Tipos de teste | Test Strategist | Pede testes de segurança (de permissão, de entrada maliciosa, pentest antes do lançamento) |
| Pipeline de CI/CD | DevOps Engineer | Indica análises de segurança automáticas (código, dependências, segredos expostos) |
| Relatório final | Metrics & Reporting Agent | Entrega riscos com ID, nível e critério de verificação |

## 3. Formato de saída

Toda resposta segue 5 blocos fixos para facilitar a consolidação pelo Metrics & Reporting Agent:

1. **Leitura do contexto**: o que proteger, de quem e com qual nível de exigência
2. **Riscos e controles** (`SEC-01`, `SEC-02`...): ameaça, probabilidade/impacto, controle, como verificar, nível
3. **Pontos para outros agentes**
4. **Conformidade (LGPD)**
5. **Perguntas em aberto**

## 4. Matriz de risco usada

| Probabilidade \ Impacto | Baixo | Médio | Alto |
|---|---|---|---|
| **Alta** | MÉDIO | ALTO | CRÍTICO |
| **Média** | BAIXO | MÉDIO | ALTO |
| **Baixa** | BAIXO | BAIXO | MÉDIO |

## 5. Métricas que o agente sugere acompanhar

| Métrica | Meta sugerida (ajustável ao contexto) |
|---|---|
| Vulnerabilidades críticas/altas abertas | 0 no lançamento |
| Dependências com vulnerabilidade conhecida | 0 críticas |
| Segredos expostos no repositório | 0 |
| Rotas/telas protegidas por autenticação e permissão | 100% das não públicas |
| Tempo para corrigir vulnerabilidade crítica | até 7 dias |
| Teste de restauração de backup | pelo menos 1 por trimestre |

## 6. Arquivos

- [`PROMPT.md`](PROMPT.md): prompt de sistema completo do agente
- [`EXEMPLO-INTERACAO.md`](EXEMPLO-INTERACAO.md): teste do agente com um briefing de exemplo
- [`CURIOSIDADES.md`](CURIOSIDADES.md): respostas às perguntas de reflexão (parte deste agente)
- [`README.md`](README.md): este documento (ficha, escopo, formato de saída, matriz de risco, métricas e evidências)
- [`workflow-security-analyst.json`](workflow-security-analyst.json): workflow final do n8n, **sem credenciais**. Tem 2 gatilhos: o chat, para testes, e *When Executed by Another Workflow*, que recebe o campo **`mensagem`** do Quality Orchestrator AI. Os dois levam ao AI Agent (OpenAI Chat Model apontando para o LM Studio + Simple Memory), que devolve a resposta no campo **`output`**
- [`COMO-RODAR.md`](COMO-RODAR.md): passo a passo para instalar e rodar (LM Studio, Node.js, n8n, importação, credencial, publicação, testes), seção **"Migrar para a máquina central"** e seção **"Problemas comuns"**
- [`evidencias/`](evidencias/): prints numerados do agente funcionando (veja a seção 7)
  - `01-lmstudio-running.png` · `02-workflow-n8n.png` · `03-credencial-n8n.png` · `04-resposta-agente.png` · `05-teste-memoria.png` · `06-executions.png` · `07-chat-workflow-final.png`
- [`workflow-security-analyst-ollama.json`](workflow-security-analyst-ollama.json): o mesmo workflow para rodar no **Ollama** (`llama3.2:3b`, Context Length 8192), **sem credenciais** e ainda não testado (veja `COMO-RODAR.md`, "Rodar com Ollama")
- [`integracao/workflow-exemplo-orquestracao.json`](integracao/workflow-exemplo-orquestracao.json): exemplo de orquestração em fluxo fixo (briefing → Security Analyst → relatório), base para encaixar os outros agentes
- [`teste/`](teste/): teste de qualidade do agente com código que tem 14 falhas plantadas (veja `COMO-RODAR.md`, seção 7.2)
  - `app_pedidos.py`: código enviado ao agente · `GABARITO.md`: as 14 falhas (**não enviar ao agente**) · `workflow-teste-app-pedidos.json`: workflow que envia o código pelo campo `mensagem` · `RESULTADOS.md`: respostas antes e depois do ajuste do prompt

## 7. Evidências de funcionamento

Testes feitos em 30/11/2026 no n8n 2.49 com o modelo local `llama-3.2-3b-instruct` (LM Studio 0.4.29). Passo a passo para reproduzir: [`COMO-RODAR.md`](COMO-RODAR.md). Texto completo das respostas: [`EXEMPLO-INTERACAO.md`](EXEMPLO-INTERACAO.md#resposta-obtida-no-n8n-evidência).

**01. LM Studio rodando:** servidor *Running* em `http://127.0.0.1:1234` e modelo `llama-3.2-3b-instruct` *READY*. O log mostra 2521 tokens, o mesmo total da execução do teste de memória no n8n.

![01 - LM Studio rodando](evidencias/01-lmstudio-running.png)

**02. Workflow no n8n:** versão final publicada, com os 2 gatilhos (chat e sub-workflow do orquestrador) ligados ao AI Agent, ao modelo e à memória.

![02 - Workflow no n8n](evidencias/02-workflow-n8n.png)

**03. Credencial:** *OpenAI account* com *Connection tested successfully*, API Key oculta e Base URL `http://127.0.0.1:1234/v1`.

![03 - Credencial no n8n](evidencias/03-credencial-n8n.png)

**04. Resposta do agente:** análise de segurança do briefing de exemplo (clínicas veterinárias), em português e com riscos `SEC-01` a `SEC-04`, gerada em 2min23s.

![04 - Resposta do agente](evidencias/04-resposta-agente.png)

**05. Teste de memória:** na mesma conversa, o agente resume corretamente o SEC-01 (injeção SQL) da resposta anterior.

![05 - Teste de memória](evidencias/05-teste-memoria.png)

**06. Execuções:** as execuções com sucesso. As tentativas em vermelho são de antes da correção do erro `reading 'message'` (Base URL sem `/v1`), documentada em *Problemas comuns* no `COMO-RODAR.md`.

![06 - Execuções no n8n](evidencias/06-executions.png)

**07. Chat no workflow final:** com os 2 gatilhos, o chat continua respondendo e lembrando a mensagem anterior (painel do Simple Memory à direita).

![07 - Chat no workflow final](evidencias/07-chat-workflow-final.png)

**Teste da chamada pelo orquestrador (sub-workflow):** um workflow de teste chamou o Security Analyst com o campo `mensagem` e recebeu a análise completa no campo `output`, em 155s (execução *integrated* com sucesso). Detalhes em `COMO-RODAR.md`, seção 7.1.
