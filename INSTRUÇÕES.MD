# MONTAGEM DO WORKFLOW — RUMO AO ESTRELATO / CODEGUARDIAN AI

## 1. Apresentação

Este documento descreve a montagem do workflow CodeGuardian AI utilizando n8n, LM Studio e o modelo Llama 3.1 8B Instruct.

A arquitetura utiliza oito agentes especializados:

1. Quality Orchestrator;
2. Requirements Reviewer;
3. Architecture Inspector;
4. Code Practices Advisor;
5. Test Strategist;
6. DevOps Engineer;
7. Security Analyst;
8. Metrics & Reporting Agent.

O processo começa com o envio de um briefing pelo chat. O Quality Orchestrator organiza as informações e distribui as atividades entre seis especialistas. Depois, os resultados passam por uma etapa de consolidação automática e são enviados ao Metrics & Reporting Agent, responsável pelo relatório final.

**Arquivo de referência:** `Code guardian ai (Versão final).json`

---

# 2. Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| n8n | Construção e execução do workflow |
| LM Studio | Disponibilização local do modelo de IA |
| Llama 3.1 8B Instruct | Processamento das análises |
| Chat Trigger | Recebimento das mensagens e arquivos |
| AI Agent | Execução dos agentes especializados |
| Merge | Sincronização das respostas |
| Code Node | Processamento e cálculo dos indicadores |
| Convert to File | Geração do relatório em Markdown |
| Edit Fields (Set) | Preparação da resposta final do chat |

## 2.1. Configuração do modelo

O workflow utiliza o modelo:

`meta-llama-3.1-8b-instruct`

Configurações registradas nos nós de modelo:

| Parâmetro | Valor |
|---|---|
| Modelo | meta-llama-3.1-8b-instruct |
| Max Tokens | 3000 |
| Temperature | 0.2 |
| Timeout | 600000 ms |
| Provedor | LM Studio |
| Integração | Compatível com OpenAI API |

Cada agente possui seu próprio nó de modelo conectado à respectiva entrada de Chat Model.

---

# 3. Preparação do ambiente

## Etapa 1 — Preparar o LM Studio

1. Abrir o LM Studio.
2. Disponibilizar o modelo Llama 3.1 8B Instruct.
3. Carregar o modelo.
4. Acessar a área de servidor local.
5. Iniciar o servidor.
6. Conferir o endereço da API local.
7. Verificar se o modelo está disponível para receber requisições.

O servidor precisa permanecer disponível enquanto o workflow estiver realizando as análises.

## Etapa 2 — Configurar a credencial no n8n

1. Abrir o n8n.
2. Acessar a área de credenciais.
3. Criar ou selecionar uma credencial compatível com OpenAI API.
4. Informar o endereço local disponibilizado pelo LM Studio.
5. Preencher a chave de API conforme a configuração do servidor.
6. Salvar a credencial.
7. Conferir a conexão.

**Observação:** o arquivo exportado referencia a credencial `OpenAI account`, mas não contém a chave secreta. A credencial precisa existir e estar configurada na instalação que executará o workflow.

---

# 4. Importação do workflow

## Etapa 3 — Importar o arquivo JSON

1. Abrir o n8n.
2. Acessar Workflows.
3. Abrir o menu de opções.
4. Selecionar a opção de importação de workflow.
5. Escolher o arquivo `Code guardian ai (Versão final).json`.
6. Aguardar a importação.
7. Conferir os nós e as conexões.
8. Verificar as credenciais dos nós de modelo.

A importação recupera a estrutura do workflow, incluindo:

- Nós de entrada.
- Agentes.
- Nós de modelo.
- Conexões.
- Prompts.
- Código de consolidação.
- Geração do relatório.
- Preparação da resposta final.

A exportação está marcada como inativa. A ativação deve ocorrer somente depois da configuração e dos testes.

---

# 5. Montagem da entrada

## Etapa 4 — When chat message received

**Tipo:** Chat Trigger.

**Função:** receber o briefing enviado pelo usuário.

Configuração registrada:

- Upload de arquivos habilitado.
- Tipos aceitos incluem arquivos de texto, PDF, JSON, XML, imagens, ZIP e documentos Office.
- Saída principal conectada ao Quality Orchestrator.

O usuário pode enviar uma descrição do projeto e, conforme o suporte efetivo do Chat Trigger, anexar documentos para análise.

### Conexão

`When chat message received → Quality Orchestrator`

### Atenção

O upload habilitado não comprova, por si só, que o conteúdo de todos os formatos é extraído e interpretado pelos agentes. É necessário testar a leitura de cada tipo de arquivo e verificar se o conteúdo chega ao briefing.

---

# 6. Montagem do Quality Orchestrator

## Etapa 5 — LM Studio Model

**Tipo:** Chat Model compatível com OpenAI.

Esse nó fornece o modelo de linguagem ao Quality Orchestrator.

Configurações:

- Modelo: `meta-llama-3.1-8b-instruct`.
- Max Tokens: `3000`.
- Temperature: `0.2`.
- Timeout: `600000 ms`.
- Credencial: `OpenAI account`.

### Conexão

`LM Studio Model → Quality Orchestrator (Chat Model)`

## Etapa 6 — Quality Orchestrator

**Tipo:** AI Agent.

**Identidade definida no prompt:** Rafael Martins.

**Responsabilidade:** coordenar o processo de avaliação.

O agente recebe a mensagem original e organiza:

1. Identificação do projeto.
2. Fatos informados.
3. Informações ausentes.
4. Missão de cada especialista.
5. Material disponível para análise.

O Orchestrator não deve substituir os especialistas nem realizar a consolidação final.

### Regras do agente

- Não inventar informações.
- Não transformar hipóteses em fatos.
- Não gerar ocorrências ou IDs.
- Não analisar riscos no lugar dos especialistas.
- Informar o que não foi fornecido.
- Distribuir responsabilidades de acordo com cada especialidade.

### Conexões principais

`When chat message received → Quality Orchestrator`

`Quality Orchestrator → Requirements Reviewer`

`Quality Orchestrator → Architecture Inspector`

`Quality Orchestrator → Code Practices Advisor`

`Quality Orchestrator → Test Strategist`

`Quality Orchestrator → DevOps Engineer`

`Quality Orchestrator → Security Analyst`

A saída do Orchestrator é utilizada como contexto pelos seis especialistas.

---

# 7. Montagem dos especialistas

## Etapa 7 — Requirements Reviewer

**Tipo:** AI Agent.

**Identidade definida no prompt:** Beatriz Almeida.

**Prefixo dos achados:** REQ.

### Responsabilidade

Analisar os requisitos funcionais e não funcionais, regras de negócio, ambiguidades e critérios de aceitação.

### Principais atividades

- Identificar requisitos funcionais.
- Identificar requisitos não funcionais.
- Analisar regras de negócio.
- Identificar ambiguidades e contradições.
- Avaliar critérios de aceitação.
- Identificar requisitos ausentes.
- Avaliar prioridades do MVP.

### Entrada

Recebe:

- Briefing original.
- Plano do Quality Orchestrator.

### Saída

JSON contendo:

- Identificação do agente.
- Status.
- Achados.
- Classificação.
- Probabilidade.
- Impacto.
- Severidade.
- Evidências.
- Recomendações.
- Pressupostos.
- Perguntas em aberto.

### Conexão

`Quality Orchestrator → Requirements Reviewer → Aguardar especialistas (entrada 0)`

---

## Etapa 8 — Architecture Inspector

**Tipo:** AI Agent.

**Identidade definida no prompt:** Helena Martins.

**Prefixo dos achados:** ARC.

### Responsabilidade

Avaliar a organização estrutural e arquitetural do software.

### Principais atividades

- Analisar a separação entre componentes.
- Avaliar responsabilidades.
- Identificar dependências.
- Analisar integrações.
- Avaliar estrutura de API.
- Considerar modelo de dados.
- Avaliar a coerência arquitetural com o contexto do projeto.

### Entrada

Recebe:

- Briefing original.
- Plano do Quality Orchestrator.

### Saída

JSON estruturado com achados identificados pelo prefixo ARC.

### Conexão

`Quality Orchestrator → Architecture Inspector → Aguardar especialistas (entrada 1)`

---

## Etapa 9 — Code Practices Advisor

**Tipo:** AI Agent.

**Identidade definida no prompt:** Lucas Ferreira.

**Prefixo dos achados:** COD.

### Responsabilidade

Avaliar as práticas de desenvolvimento e a qualidade do código.

### Principais atividades

- Analisar organização do código.
- Avaliar legibilidade.
- Identificar duplicações.
- Analisar nomenclatura.
- Avaliar tratamento de erros.
- Identificar dificuldades de manutenção.
- Recomendar melhorias de organização.

### Entrada

Recebe:

- Briefing original.
- Plano do Quality Orchestrator.

### Saída

JSON estruturado com achados identificados pelo prefixo COD.

### Conexão

`Quality Orchestrator → Code Practices Advisor → Aguardar especialistas (entrada 2)`

---

## Etapa 10 — Test Strategist

**Tipo:** AI Agent.

**Identidade definida no prompt:** Mariana Costa.

**Prefixo dos achados:** TST.

### Responsabilidade

Avaliar a estratégia de testes e os mecanismos de validação do software.

### Principais atividades

- Avaliar testes unitários.
- Avaliar testes de integração.
- Identificar cenários funcionais.
- Identificar cenários negativos.
- Avaliar critérios de aprovação.
- Identificar lacunas de validação.
- Recomendar estratégias de testes.

### Entrada

Recebe:

- Briefing original.
- Plano do Quality Orchestrator.

### Saída

JSON estruturado com achados identificados pelo prefixo TST.

### Conexão

`Quality Orchestrator → Test Strategist → Aguardar especialistas (entrada 3)`

---

## Etapa 11 — DevOps Engineer

**Tipo:** AI Agent.

**Identidade definida no prompt:** André Oliveira.

**Prefixo dos achados:** DEV.

### Responsabilidade

Avaliar infraestrutura, entrega, implantação e continuidade operacional.

### Principais atividades

- Avaliar CI/CD.
- Analisar build e deploy.
- Avaliar ambientes.
- Identificar riscos de configuração.
- Avaliar armazenamento de segredos.
- Analisar monitoramento e logs.
- Avaliar backup e recuperação.
- Recomendar melhorias operacionais.

### Entrada

Recebe:

- Briefing original.
- Plano do Quality Orchestrator.

### Saída

JSON estruturado com achados identificados pelo prefixo DEV.

### Conexão

`Quality Orchestrator → DevOps Engineer → Aguardar especialistas (entrada 4)`

---

## Etapa 12 — Security Analyst

**Tipo:** AI Agent.

**Identidade definida no prompt:** Rafael Duarte.

**Prefixo dos achados:** SEC.

### Responsabilidade

Analisar riscos de segurança da informação e proteção de dados.

### Principais atividades

- Avaliar autenticação.
- Avaliar autorização.
- Identificar riscos de acesso indevido.
- Analisar injeção.
- Avaliar XSS.
- Analisar proteção de dados.
- Avaliar exposição de segredos.
- Considerar requisitos da LGPD.
- Recomendar controles proporcionais ao projeto.

### Entrada

Recebe:

- Briefing original.
- Plano do Quality Orchestrator.

### Saída

JSON contendo:

- Identificação do agente.
- Status.
- Contexto.
- Achados.
- Classificação.
- Probabilidade.
- Impacto.
- Severidade.
- Evidências.
- Recomendações.
- Verificação.
- Informações sobre LGPD.
- Pontos para outros agentes.
- Pressupostos.
- Perguntas em aberto.

### Conexão

`Quality Orchestrator → Security Analyst → Aguardar especialistas (entrada 5)`

### Regra importante

O agente deve diferenciar:

- Vulnerabilidade confirmada.
- Risco potencial.
- Controle implementado.
- Controle não verificado.

A falta de informação não deve ser tratada automaticamente como vulnerabilidade.

---

# 8. Configuração dos modelos dos especialistas

## Etapa 13 — Conectar os nós de modelo

Cada especialista possui seu próprio nó LM Studio Model.

| Nó de modelo | Agente conectado |
|---|---|
| LM Studio Model | Quality Orchestrator |
| LM Studio Model1 | Requirements Reviewer |
| LM Studio Model2 | Architecture Inspector |
| LM Studio Model3 | Code Practices Advisor |
| LM Studio Model4 | Test Strategist |
| LM Studio Model5 | DevOps Engineer |
| LM Studio Model6 | Metrics & Reporting Agent |
| LM Studio Model7 | Security Analyst |

Todos utilizam a mesma configuração de modelo:

- `meta-llama-3.1-8b-instruct`
- Max Tokens: `3000`
- Temperature: `0.2`
- Timeout: `600000 ms`

Cada saída de modelo deve ser conectada à entrada Chat Model do respectivo AI Agent.

---

# 9. Sincronização dos especialistas

## Etapa 14 — Aguardar especialistas

**Tipo:** Merge.

**Nome do nó:** `Aguardar especialistas`.

**Configuração:** seis entradas.

### Função

Receber as respostas dos seis especialistas e sincronizar o fluxo antes do cálculo dos indicadores.

### Mapeamento das entradas

| Entrada do Merge | Especialista |
|---|---|
| 0 | Requirements Reviewer |
| 1 | Architecture Inspector |
| 2 | Code Practices Advisor |
| 3 | Test Strategist |
| 4 | DevOps Engineer |
| 5 | Security Analyst |

### Conexão

Os seis especialistas devem chegar ao mesmo nó Merge.

Depois:

`Aguardar especialistas → Calcular indicadores`

### Atenção

O Merge precisa estar configurado com seis entradas. A sincronização deve ser testada para verificar se o fluxo realmente recebe as seis respostas.

O uso de `continueRegularOutput` nos especialistas permite que determinadas falhas não interrompam imediatamente o fluxo. Entretanto, isso não garante que a resposta produzida será um JSON válido.

---

# 10. Cálculo dos indicadores

## Etapa 15 — Calcular indicadores

**Tipo:** Code Node.

**Nome:** `Calcular indicadores`.

### Função

Processar as respostas dos especialistas, interpretar os JSONs e produzir uma base consolidada para o relatório.

### Funcionamento do código

O código:

1. Identifica os seis especialistas.
2. Recupera a saída de cada agente.
3. Remove delimitadores de Markdown dos blocos JSON.
4. Tenta interpretar o conteúdo com `JSON.parse`.
5. Identifica especialistas sem JSON válido.
6. Conta os achados.
7. Organiza os resultados por severidade.
8. Organiza os resultados por classificação.
9. Organiza os resultados por especialista.
10. Identifica títulos semelhantes entre especialistas.
11. Organiza destaques por especialista.
12. Ordena prioridades.
13. Prepara o campo `relatorio_base`.

### Indicadores calculados

- Total de ocorrências.
- Quantidade por severidade.
- Quantidade por classificação.
- Quantidade por especialista.
- Especialistas sem JSON válido.
- Classificações fora do padrão.
- Temas repetidos por três ou mais especialistas.

### Saída

O nó retorna um objeto contendo:

- `relatorio_base`
- `repetidas`
- `total`
- `porSeveridade`
- `porClassificacao`
- `porAgente`
- `invalidos`

### Conexão

`Aguardar especialistas → Calcular indicadores → Metrics & Reporting Agent`

### Limitação importante identificada

O código identifica temas repetidos, mas não realiza uma deduplicação completa das ocorrências antes de calcular o total.

Portanto, o indicador de temas repetidos não deve ser interpretado como quantidade de duplicidades efetivamente removidas.

Também é necessário validar se todas as classificações emitidas pelos especialistas são reconhecidas pelo código.

---

# 11. Montagem do relatório final

## Etapa 16 — Metrics & Reporting Agent

**Tipo:** AI Agent.

**Identidade definida no prompt:** Eduardo Mendes.

### Responsabilidade

Receber os indicadores calculados e elaborar o relatório final.

### Entrada

Recebe o conteúdo de `relatorio_base`, produzido pelo Code Node.

### Regras principais

- Copiar os indicadores calculados.
- Não inventar métricas.
- Não alterar os números recebidos.
- Preservar os IDs dos especialistas.
- Não criar ocorrências novas.
- Não confundir recomendações com problemas.
- Informar limitações.
- Não declarar o projeto aprovado sem critérios.
- Produzir o relatório em português e Markdown.

### Estrutura final prevista

1. Identificação da avaliação.
2. Resumo executivo.
3. Indicadores consolidados.
4. Distribuição dos riscos.
5. Análise por especialidade.
6. Prioridades de melhoria.
7. Limitações da avaliação.
8. Conclusão.
9. Proposta de software.

### Seção 9: Proposta de software

O prompt de entrada do agente pede a seção `9. Proposta de software`, mas o System Message define só oito seções.

A seção 9 deve ser mantida, porque a proposta de software é o produto final pedido no projeto. Na [execução registrada](evidencias/relatorio-final.md), o relatório saiu com as nove seções. Para acabar com a contradição, falta atualizar o System Message.

### Conexão

`Calcular indicadores → Metrics & Reporting Agent`

---

# 12. Geração do arquivo

## Etapa 17 — Gerar arquivo do relatório

**Tipo:** Convert to File.

**Nome:** `Gerar arquivo do relatório`.

### Configuração

- Operation: `toText`.
- Source Property: `output`.
- File Name:

`relatorio_codeguardian_{{ $now.toFormat('yyyy-MM-dd_HH-mm') }}.md`

### Função

Transformar a saída textual do Metrics & Reporting Agent em um arquivo Markdown.

O nome do arquivo inclui data e horário de geração.

### Conexão

`Metrics & Reporting Agent → Gerar arquivo do relatório`

O resultado é um arquivo `.md`, adequado para leitura e documentação.

---

# 13. Preparação da resposta do chat

## Etapa 18 — Relatório final (chat)

**Tipo:** Edit Fields (Set).

**Nome:** `Relatório final (chat)`.

### Configuração

Criar o campo:

| Campo | Valor |
|---|---|
| Nome | `output` |
| Tipo | String |
| Valor | `{{ $('Metrics & Reporting Agent').first().json.output }}` |

### Função

Recuperar a saída textual do Metrics & Reporting Agent e disponibilizá-la como resposta final do chat.

### Conexão

`Gerar arquivo do relatório → Relatório final (chat)`

---

# 14. Conexões completas do workflow

A sequência principal deve ficar organizada da seguinte maneira:

```text
When chat message received
          |
          v
Quality Orchestrator
          |
          +-------------------------------+
          |       |       |       |       |
          v       v       v       v       v
        REQ      ARC     COD     TST     DEV
          |       |       |       |       |
          +-------+-------+-------+-------+
                          |
                          v
                    Security Analyst
                          |
                          v
                 Aguardar especialistas
                          |
                          v
                  Calcular indicadores
                          |
                          v
               Metrics & Reporting Agent
                          |
                          v
               Gerar arquivo do relatório
                          |
                          v
                Relatório final (chat)
```

**Observação:** o diagrama acima é uma representação simplificada. No workflow real, os seis especialistas são conectados em paralelo ao Merge, cada um em uma entrada específica.

Além das conexões principais, cada agente recebe sua conexão de Chat Model individual.

---

# 15. Testes após a montagem

Depois de configurar todos os nós, realizar testes em etapas.

## Teste 1 — Entrada do chat

Objetivo: verificar se o briefing chega corretamente.

Procedimento:

1. Abrir o chat do workflow.
2. Enviar uma descrição de projeto.
3. Executar o workflow.
4. Inspecionar a saída do Chat Trigger.

Resultado esperado: mensagem recebida e encaminhada ao Quality Orchestrator.

## Teste 2 — Quality Orchestrator

Objetivo: verificar a organização do briefing.

Procedimento:

1. Enviar um briefing com nome, objetivo, tecnologias e funcionalidades.
2. Executar o fluxo.
3. Inspecionar a saída do Orchestrator.

Resultado esperado: identificação, fatos informados, informações ausentes e missões dos especialistas.

## Teste 3 — Especialistas

Objetivo: verificar se os seis agentes executam suas análises.

Procedimento:

1. Executar o briefing.
2. Inspecionar individualmente os seis nós.
3. Conferir o conteúdo das respostas.
4. Validar o formato JSON.
5. Conferir os identificadores de cada especialista.

Resultado esperado: seis respostas com estrutura compatível com o formato esperado pelo Code Node.

## Teste 4 — Merge

Objetivo: verificar a sincronização das respostas.

Procedimento:

1. Executar os seis especialistas.
2. Inspecionar o nó `Aguardar especialistas`.
3. Conferir as seis entradas.
4. Verificar se todas as respostas foram recebidas.

Resultado esperado: dados dos seis especialistas disponíveis para a etapa seguinte.

## Teste 5 — Indicadores

Objetivo: verificar o processamento dos resultados.

Procedimento:

1. Executar o Code Node.
2. Conferir o total de ocorrências.
3. Conferir a distribuição por severidade.
4. Conferir a distribuição por classificação.
5. Conferir a distribuição por agente.
6. Verificar a identificação de respostas inválidas.

Resultado esperado: objeto `relatorio_base` preenchido com dados consistentes.

## Teste 6 — Relatório final

Objetivo: verificar a consolidação textual.

Procedimento:

1. Executar o Metrics & Reporting Agent.
2. Conferir as nove seções.
3. Verificar se os números correspondem aos indicadores.
4. Conferir a preservação dos IDs.
5. Verificar se não foram inventados resultados.

Resultado esperado: relatório em Markdown com informações rastreáveis.

## Teste 7 — Arquivo e chat

Objetivo: verificar a entrega do resultado.

Procedimento:

1. Executar `Gerar arquivo do relatório`.
2. Conferir se o arquivo `.md` foi produzido.
3. Abrir o arquivo e verificar seu conteúdo.
4. Conferir a saída de `Relatório final (chat)`.

Resultado esperado: relatório disponível em arquivo e resposta textual preparada para o chat.

## Teste 8 — Upload de documentos

Objetivo: verificar a entrada de arquivos.

Procedimento:

1. Abrir o chat.
2. Anexar um arquivo de teste.
3. Enviar uma solicitação de análise.
4. Inspecionar a saída do Chat Trigger.
5. Verificar se o conteúdo do arquivo foi extraído.
6. Conferir se o conteúdo chegou aos especialistas.

Resultado esperado: conteúdo do arquivo disponível para análise.

Apenas habilitar o upload não comprova que a extração e a leitura foram realizadas corretamente.

---

# 16. Problemas identificados na versão final

A estrutura foi organizada para atender ao fluxo multiagente, mas alguns pontos ainda precisam de validação ou correção.

| Identificação | Problema | Ação necessária |
|---|---|---|
| WF-01 | Inconsistência entre oito e nove seções do relatório. | Atualizar o System Message do Metrics & Reporting para nove seções. |
| WF-02 | Código identifica temas repetidos, mas não elimina duplicidades. | Implementar deduplicação com rastreabilidade. |
| WF-03 | Classificações dos agentes podem apresentar diferenças de nomenclatura. | Padronizar os valores aceitos. |
| WF-04 | Upload habilitado sem comprovação de extração de todos os formatos. | Testar e validar leitura de arquivos. |
| WF-05 | Workflow exportado como inativo. | Conferir credenciais, executar testes e ativar. |

## 16.1. Padronização das classificações

Os especialistas precisam utilizar valores compatíveis com o processamento automático.

É necessário conferir especialmente as diferenças entre:

- `controle_nao_verificado`
- `nao_verificado`
- `vulnerabilidade_confirmada`
- `problema_confirmado`
- `risco_potencial`
- `controle_implementado`

A classificação deve preservar o significado de cada agente, sem transformar ausência de informação em problema confirmado.

## 16.2. Deduplicação

O Code Node atual identifica temas repetidos entre três ou mais especialistas.

Isso não equivale à remoção de achados duplicados.

A melhoria deve:

1. Identificar possíveis duplicidades.
2. Comparar evidências e contexto.
3. Preservar os IDs originais.
4. Registrar os agentes envolvidos.
5. Evitar excluir problemas diferentes apenas porque seus títulos são semelhantes.
6. Calcular indicadores com base na regra de contagem definida.

---

# 17. Checklist de montagem

- [ ] LM Studio instalado e modelo disponível.
- [ ] Servidor local iniciado.
- [ ] Credencial configurada no n8n.
- [ ] JSON importado.
- [ ] Chat Trigger configurado.
- [ ] Quality Orchestrator conectado ao modelo.
- [ ] Requirements Reviewer conectado ao modelo.
- [ ] Architecture Inspector conectado ao modelo.
- [ ] Code Practices Advisor conectado ao modelo.
- [ ] Test Strategist conectado ao modelo.
- [ ] DevOps Engineer conectado ao modelo.
- [ ] Security Analyst conectado ao modelo.
- [ ] Metrics & Reporting Agent conectado ao modelo.
- [ ] Seis especialistas conectados ao Merge.
- [ ] Merge configurado com seis entradas.
- [ ] Code Node conferido.
- [ ] Metrics & Reporting conectado ao Code Node.
- [ ] Conversão para arquivo Markdown configurada.
- [ ] Nó de resposta final configurado.
- [ ] Teste de briefing realizado.
- [ ] Teste individual dos especialistas realizado.
- [ ] Teste de consolidação realizado.
- [ ] Teste de geração do arquivo realizado.
- [ ] Teste de upload realizado.
- [ ] Inconsistências identificadas e corrigidas.
- [ ] Workflow validado antes da ativação.

---

# 18. Considerações finais

O CodeGuardian AI utiliza uma arquitetura multiagente em que cada especialista atua em uma área específica da qualidade de software.

O Quality Orchestrator organiza o briefing e distribui as tarefas. Os seis especialistas realizam suas análises de maneira paralela. O Merge sincroniza as respostas, o Code Node processa os indicadores e o Metrics & Reporting Agent transforma os resultados em um relatório técnico.

A estrutura também contempla a geração de um arquivo Markdown e a preparação da resposta final no chat.

A montagem técnica, entretanto, não deve ser confundida com a validação completa do sistema. A confiabilidade depende da qualidade das respostas, da consistência dos JSONs, da rastreabilidade dos achados e da precisão dos indicadores.

**Rumo ao Estrelato: analisar com responsabilidade, medir com precisão e evoluir com evidências.**