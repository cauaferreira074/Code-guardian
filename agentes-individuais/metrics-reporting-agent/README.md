# Metrics & Reporting Agent — CodeGuardian AI

> Agente responsável por consolidar as análises dos demais agentes e gerar o **relatório final de qualidade** do software.
> Construído com **LM Studio** (modelo de linguagem local) e **n8n** (automação do fluxo).

**Autor:** Abraão · **Data:** 02/12/2026

> Esta é a versão individual do agente, com dados simulados. A versão que roda com a equipe está no [workflow principal](<../../Estrutura_principal/Code guardian ai (Versão final).json>).

---

## 1. Contexto do projeto

O **CodeGuardian AI** é um sistema multiagente que simula uma equipe autônoma de QA (Quality Assurance) trabalhando com um orquestrador. Os agentes analisam, por meio de diálogo em linguagem natural, as decisões de projeto, práticas de desenvolvimento, testes e documentação de um sistema em planejamento. Eles **não geram código**: discutem critérios de qualidade, boas práticas, riscos de falhas e melhorias de processo.

A equipe é composta por 8 agentes:

| Agente | Papel |
| --- | --- |
| Quality Orchestrator AI | Coordena os demais agentes e integra os resultados |
| Requirements Reviewer | Verifica clareza, completude e rastreabilidade dos requisitos |
| Architecture Inspector | Avalia modularidade, acoplamento e padrões de design |
| Code Practices Advisor | Recomenda convenções e padrões de codificação |
| Test Strategist | Define tipos de teste e critérios de aceitação |
| DevOps Engineer | Sugere automação de CI/CD e controle de qualidade contínua |
| Security Analyst | Identifica vulnerabilidades e falhas potenciais |
| **Metrics & Reporting Agent** | **Consolida métricas e gera o relatório de qualidade final** |

**Agente escolhido por mim:** Metrics & Reporting Agent (gerador de relatórios e indicadores).

---

## 2. Objetivo do meu agente

Receber os resultados dos outros agentes (nota, riscos e observações), calcular as métricas gerais e escrever um relatório final padronizado, sem inventar dados.

---

## 3. Ferramentas utilizadas

| Ferramenta | Função |
| --- | --- |
| **LM Studio** | Executa o modelo de linguagem localmente e expõe uma API compatível com a da OpenAI |
| **Modelo: Meta Llama 3.1 8B Instruct (Q4_K_M, ~4,92 GB)** | "Cérebro" do agente, responsável por redigir o relatório |
| **n8n** | Monta o fluxo (gatilho, cálculo das métricas e chamada ao modelo) |

---

## 4. Arquitetura do fluxo

```
Gatilho manual  →  Code (calcula a média)  →  AI Agent  ←  Modelo de Chat OpenAI (LM Studio)
```

| Nó | O que faz |
| --- | --- |
| **Gatilho manual** | Inicia o fluxo ao clicar em "Execute" |
| **Code** | Reúne os resultados dos agentes e **calcula a média das notas** de forma determinística |
| **AI Agent** | Recebe os dados e o System Prompt e escreve o relatório |
| **Modelo de Chat OpenAI** | Conecta o AI Agent ao modelo rodando no LM Studio |

**Decisão de projeto:** os números são calculados no nó **Code**, e a IA apenas interpreta e redige. Isso evita erros de cálculo, comuns em modelos pequenos (veja a seção 7).

---

## 5. Passo a passo da configuração

### 5.1 LM Studio

1. Instalar o LM Studio.
2. Em **Model Search**, baixar o modelo **Meta Llama 3.1 8B Instruct (GGUF, Q4_K_M)**.
3. Carregar o modelo (**Load Model**).
4. Na aba **Model Server**, ligar o servidor local (**Running**), disponível em `http://localhost:1234/v1`.

### 5.2 n8n

1. Criar um novo workflow e adicionar o **Gatilho manual**.
2. Adicionar um nó **Code** para calcular a média (código na seção 6.3).
3. Adicionar o nó **AI Agent** e configurar:
   - **Fonte para o Prompt:** `Define below`
   - **Prompt (Mensagem do Usuário):** ver seção 6.2
   - **Mensagem do Sistema:** ver seção 6.1
4. Conectar o sub-nó **OpenAI Chat Model** ao AI Agent, com:
   - **Credencial:** nova credencial com
     - API Key: `lm-studio` (qualquer valor, o LM Studio não valida)
     - Base URL: `http://localhost:1234/v1`
   - **Modelo:** `By ID` → `meta-llama-3.1-8b-instruct`
   - **Use a API de Respostas:** desligado
   - **Sampling Temperature:** `0.2` (respostas mais estáveis)
5. Executar com **Execute** e verificar a saída do AI Agent na aba **Produção**.

---

## 6. Prompts e código utilizados

### 6.1 System Prompt (Mensagem do Sistema)

```
Você é o Metrics & Reporting Agent do CodeGuardian AI, um analista de
indicadores objetivo e organizado. Fala em português, tom profissional
e direto. Valoriza clareza, evidência e rastreabilidade.

Objetivo: consolidar as análises dos outros agentes e produzir o
relatório final de qualidade do software.

Regras obrigatórias:
- Use apenas as informações recebidas. Nunca invente dados.
- Mantenha os nomes dos agentes exatamente como recebidos, em inglês.
  Não traduza (ex.: "Security Analyst" é analista de SEGURANÇA).
- Escreva a média geral informada na entrada no Resumo executivo. Não
  recalcule.
- A tabela deve ter uma linha para CADA agente recebido.
- Liste TODOS os riscos recebidos em "Principais riscos".
- Cada risco deve ter uma recomendação correspondente.
- Só aponte conflito entre agentes se houver informações contraditórias
  na entrada. Caso contrário, escreva "Nenhum conflito identificado" e
  não mencione conflitos na conclusão.
- Estrutura: 1) Resumo executivo 2) Tabela de métricas 3) Principais
  riscos 4) Conflitos entre agentes 5) Recomendações priorizadas
  6) Conclusão.
- Não gere código.
```

No arquivo `fluxo-n8n.json`, este prompt começa também com a personalidade usada no workflow principal (Eduardo Mendes).

### 6.2 Prompt do usuário (entrada)

```
Resultados das análises dos agentes:
{{ $json.texto }}

Média geral das notas (já calculada, use exatamente este valor): {{ $json.media }}

Gere o relatório final de qualidade.
```

### 6.3 Código do nó Code (cálculo das métricas)

```javascript
const agentes = [
  { nome: "Requirements Reviewer", nota: 5, riscos: "Requisitos ambíguos e sem rastreabilidade" },
  { nome: "Architecture Inspector", nota: 8, riscos: "Alto acoplamento no módulo de pagamentos" },
  { nome: "Code Practices Advisor", nota: 7, riscos: "Falta padronização de nomes e comentários" },
  { nome: "Test Strategist", nota: 7, riscos: "Falta teste de carga e critérios de aceitação" },
  { nome: "DevOps Engineer", nota: 6, riscos: "Não há pipeline de CI/CD configurado" },
  { nome: "Security Analyst", nota: 6, riscos: "Senhas sem criptografia e sem limite de tentativas de login" }
];

const soma = agentes.reduce((total, a) => total + a.nota, 0);
const media = (soma / agentes.length).toFixed(1).replace(".", ",");
const texto = agentes
  .map(a => `${a.nome}: nota ${a.nota}/10. ${a.riscos}`)
  .join("\n");

return [{ json: { media, texto } }];
```

---

## 7. Testes realizados e problemas encontrados

### Teste 1 — Conexão n8n ↔ LM Studio
Prompt simples com dados de vendas (150 vendas, receita R$ 5.000, despesas R$ 2.000). O fluxo executou com sucesso, confirmando a comunicação entre as ferramentas.

Problemas resolvidos na configuração:

| Problema | Causa | Solução |
| --- | --- | --- |
| "Pedido ruim — verifique seus parâmetros" | Prompt vazio, fonte do prompt em "Connected Chat Trigger Node" e modelo padrão da OpenAI (`gpt-5-mini`) | Trocar para `Define below`, escrever o prompt e usar o modelo do LM Studio por ID |
| Erro persistente de requisição | Opção "Use a API de Respostas" ligada, formato que o LM Studio não aceitou | Desligar a opção |
| "Não foi possível conectar" na credencial | Servidor do LM Studio desligado | Ligar o servidor (Model Server → Running) e conferir a Base URL |

### Teste 2 — Relatório com dados simulados (1ª versão, apenas IA)

Entrada: notas e riscos de 6 agentes (média correta: **6,5**).

**Erro encontrado:** o modelo informou a média como **6,8/10**. Também deixou de listar uma recomendação para o acoplamento do módulo de pagamentos.

### Teste 3 — Relatório com média calculada no n8n (2ª versão)

Após criar o nó **Code**, surgiram outros erros de prompt:

- A média **não apareceu** no relatório;
- O modelo **traduziu "Security Analyst" como "Analista de Valores Mobiliários"** (confundiu *security* com *securities*) e traduziu/misturou os nomes de outros agentes;
- Riscos e recomendações incompletos;
- O relatório dizia que não havia conflitos e, na conclusão, pedia para "resolver os conflitos" (contradição).

**Correções aplicadas:** System Prompt mais rígido (seção 6.1), com regras para não traduzir nomes, usar a média informada, listar todos os riscos, exigir uma recomendação por risco e só citar conflitos quando houver contradição. Temperatura reduzida para `0.2`.

### Teste 4 — Resultado final
Com as correções, o relatório saiu correto e seguindo a estrutura pedida (média 6,5, seis linhas na tabela com nomes originais, riscos e recomendações correspondentes).

---

## 8. Curiosidades (respostas para o meu agente)

### 8.1 Como o papel e a personalidade do agente influenciaram as decisões finais?
O papel de analista de indicadores, com tom objetivo e foco em evidência, fez o agente produzir um relatório padronizado e sem opiniões próprias. Como é o último elo da cadeia, ele não decide a qualidade do software: ele **traduz as análises dos outros agentes em números e prioridades**. A regra de "nunca inventar dados" manteve o relatório fiel ao que os demais agentes entregaram.

### 8.2 Houve conflitos entre os agentes? Como o orquestrador poderia resolvê-los?
Nos testes com dados simulados não houve informações contraditórias. Um conflito possível seria, por exemplo, o Test Strategist pedir mais testes enquanto o DevOps Engineer quer entregas mais rápidas. O orquestrador poderia resolver definindo **critérios de prioridade** (segurança e requisitos antes de otimizações), pedindo que cada agente justifique sua posição com evidências e, se necessário, **escalando para validação humana**. No meu agente, a regra é registrar o conflito no relatório, sem decidir sozinho.

### 8.3 Riscos se o agente estivesse mal configurado (prompt mal escrito)
- **Metrics & Reporting Agent:** vivenciei na prática. Sem regras claras, o modelo errou a média (6,8 em vez de 6,5), traduziu "Security Analyst" como "Analista de Valores Mobiliários" e omitiu riscos. Em um cenário real, isso levaria a decisões erradas, como achar que a segurança não foi avaliada.
- **Demais agentes:** respostas da equipe em [`CURIOSIDADES.md`](../../CURIOSIDADES.md).

### 8.4 Melhorias para a coordenação multiagente
- **Calcular métricas fora da IA**, em um nó de código, deixando o modelo apenas para redigir;
- **Padronizar o formato de saída** de todos os agentes (nome, nota de 0 a 10, riscos e recomendações), para facilitar a consolidação;
- **Regras explícitas no prompt** (não traduzir nomes, listar todos os itens, um risco → uma recomendação);
- **Temperatura baixa** (0.2) para respostas mais consistentes;
- **Aprovação humana** antes de ações de maior impacto, como enviar o relatório por e-mail (orientação vista em aula).

---

## 9. Arquivos

- `README.md`: este documento.
- [`fluxo-n8n.json`](fluxo-n8n.json): fluxo exportado do n8n, sem credenciais.

---

## 10. Como reproduzir

1. Instale o LM Studio e o n8n.
2. Baixe o Llama 3.1 8B Instruct e ligue o servidor local.
3. Importe `fluxo-n8n.json` no n8n (menu ⋯ → Import from File).
4. Recrie a credencial (Base URL `http://localhost:1234/v1`).
5. Clique em **Execute** e veja o relatório na aba **Produção** do AI Agent.

> Se o n8n estiver em Docker, use `http://host.docker.internal:1234/v1` como Base URL.

---

## 11. Próximos passos

- Integrar com o **Quality Orchestrator AI** e com a saída real dos demais agentes da equipe;
- Definir com a equipe o formato padrão de entrada;
- Gerar o relatório automaticamente (ex.: salvar em arquivo ou enviar por e-mail, com aprovação humana).
