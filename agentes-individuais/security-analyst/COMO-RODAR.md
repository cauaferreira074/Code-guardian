# Como rodar o Security Analyst (n8n + LM Studio)

Passo a passo para instalar e executar o agente **Security Analyst** do CodeGuardian AI num computador com Windows, usando um modelo de IA **local** (sem custo e sem chave de API real).

Ambiente testado: Windows 11, 16 GB de RAM, Ryzen 5, LM Studio com `llama-3.2-3b-instruct`, Node.js 24, n8n 2.49.

> 📸 Os prints de evidência (**[PRINT n]**) ficam na pasta [`evidencias/`](evidencias/) e aparecem ao longo deste guia.

---

## 1. LM Studio (o "cérebro" local)

1. Baixe e instale o LM Studio: https://lmstudio.ai
2. Na aba **Discover**, procure e baixe o modelo **`llama-3.2-3b-instruct`** (cerca de 2 GB).
3. No menu da esquerda, em **Developer → Local Server**:
   - Carregue o modelo (**Select a model to load** → `llama-3.2-3b-instruct`). Espere o status **READY**.
   - Ligue o servidor (**Status: Running**). Ele fica em `http://localhost:1234`.
4. Teste no PowerShell:
   ```powershell
   curl.exe http://127.0.0.1:1234/v1/models
   ```
   A resposta deve listar `"id": "llama-3.2-3b-instruct"`.

**[PRINT 1]** LM Studio em *Developer → Local Server*: servidor *Running* em `http://127.0.0.1:1234` e modelo `llama-3.2-3b-instruct` *READY*. No *Server Logs*, o total de 2521 tokens às 13:36:28 é o mesmo da execução do teste de memória no n8n (PRINT 5).

![PRINT 1 - LM Studio com servidor rodando e modelo carregado](evidencias/01-lmstudio-running.png)

## 2. Node.js e npm

1. Verifique se já estão instalados:
   ```powershell
   node -v
   npm -v
   ```
2. Se não estiverem, instale a versão LTS:
   ```powershell
   winget install OpenJS.NodeJS.LTS
   ```
   Feche e abra o terminal de novo e repita o passo 1.

## 3. n8n

1. Instale globalmente:
   ```powershell
   npm install n8n -g
   ```
   > No npm 11 ou mais novo, os scripts de instalação vêm bloqueados e o `sqlite3` (o banco do n8n) fica sem o módulo nativo. Se aparecer o aviso `npm warn install-scripts`, reinstale liberando os scripts que o próprio aviso lista:
   > ```powershell
   > npm install n8n -g --allow-scripts=@parcel/watcher,isolated-vm,sqlite3,protobufjs,agent-browser,oracledb,msgpackr-extract,ssh2,@sentry/node-native-stacktrace,@sentry/node-cpu-profiler,@confluentinc/kafka-javascript,@scarf/scarf,vue-demi
   > ```
2. Confira a versão:
   ```powershell
   n8n --version
   ```

## 4. Importar o workflow

Dentro desta pasta (`security-analyst`):

```powershell
n8n import:workflow --input=workflow-security-analyst.json
```

A saída esperada é `Successfully imported 1 workflow.`

O workflow **CodeGuardian AI - Security Analyst** tem 5 nós e **2 gatilhos**, que levam ao mesmo agente:

| Nó | Função |
|---|---|
| When chat message received | Gatilho 1: recebe mensagens pelo chat do n8n (testes manuais) |
| When Executed by Another Workflow | Gatilho 2: recebe o campo de texto **`mensagem`** quando o Quality Orchestrator AI chama este agente como sub-workflow |
| AI Agent | Agente com o System Message da **"Versão otimizada para modelos pequenos"** do [`PROMPT.md`](PROMPT.md). Lê `chatInput` (chat) ou `mensagem` (orquestrador) e devolve a resposta no campo **`output`** |
| OpenAI Chat Model | Conecta ao LM Studio: modelo `llama-3.2-3b-instruct`, temperatura **0.1**, no máximo **1500 tokens** de resposta, *timeout* de 10 minutos, *Responses API* desligada |
| Simple Memory | Guarda as últimas **4** trocas de mensagens. No chat, usa a sessão do chat. Em cada chamada do orquestrador, abre uma sessão nova, para um briefing não se misturar com outro |

> O arquivo não contém credencial. Ela é criada à parte na seção 6.

## 5. Iniciar o n8n

Abra uma janela do PowerShell **só para o n8n** e deixe-a aberta:

```powershell
n8n start
```

Acesse **http://localhost:5678**. No primeiro acesso, crie a conta de dono (owner). Ela fica só no seu computador. Use uma senha sua e **não** a coloque em nenhum arquivo do projeto.

## 6. Criar a credencial

1. Abra o workflow **CodeGuardian AI - Security Analyst**.
2. Clique duas vezes no nó **OpenAI Chat Model** → **Credential to connect with** → **Create new credential**.
3. Preencha:
   - **API Key:** `lm-studio` (é um valor qualquer, porque o LM Studio não confere a chave)
   - **Base URL:** `http://127.0.0.1:1234/v1` ⚠️ **com o `/v1` no final**
4. Clique em **Save** e confira se aparece "Connection tested successfully".
5. Confira no nó: **Model** = `llama-3.2-3b-instruct` (By ID), **Use Responses API** = desligado, **Sampling Temperature** = 0.1, **Maximum Number of Tokens** = 1500, **Timeout** = 600000.
6. Salve o workflow (Ctrl+S).
7. Clique em **Publish**, no canto superior direito, até aparecer **● Published**. No n8n 2.x, **outro workflow só consegue chamar este depois de publicado**. O chat de teste funciona mesmo sem publicar. Pela linha de comando: `n8n publish:workflow --id=SGyLFKuCUSlsz1eS`.

**[PRINT 2]** Workflow final publicado (**● Published**): os 2 gatilhos (*When chat message received* e *When Executed by Another Workflow*) ligados ao AI Agent, com OpenAI Chat Model e Simple Memory.

![PRINT 2 - Workflow do n8n com os dois gatilhos](evidencias/02-workflow-n8n.png)

**[PRINT 3]** Credencial **OpenAI account** salva: *Connection tested successfully*, API Key oculta e Base URL `http://127.0.0.1:1234/v1`.

![PRINT 3 - Credencial OpenAI account no n8n](evidencias/03-credencial-n8n.png)

## 7. Testar o agente

1. No workflow, clique em **Open chat**.
2. Cole a mensagem do orquestrador que está em [`EXEMPLO-INTERACAO.md`](EXEMPLO-INTERACAO.md):
   ```
   Etapa 5 de 7 — Análise de segurança.
   Cliente: rede de clínicas veterinárias. Sistema web de agendamento de consultas, com app para tutores e painel para atendentes. O sistema guarda nome, CPF, telefone e endereço dos tutores, histórico de atendimento dos animais e pagamento online. Time: 4 desenvolvedores (2 juniores), prazo de 4 meses para o MVP. O Architecture Inspector sugeriu arquitetura em camadas com API única para app e painel.
   Security Analyst, quais são os principais riscos e controles?
   ```
3. Aguarde de 30 segundos a 2 minutos. A resposta deve vir nos 5 blocos: Leitura do contexto, Riscos e controles (`SEC-01`…), Pontos para outros agentes, Conformidade (LGPD) e Perguntas em aberto.
4. Para testar a memória, envie: *"Resuma em uma linha o risco SEC-01 que você citou."*

**[PRINT 4]** Resposta do agente à mensagem do orquestrador: *Workflow executed successfully*, os 4 nós em verde, AI Agent com sucesso em 2min23s e 2.448 tokens. O texto completo está em [`EXEMPLO-INTERACAO.md`](EXEMPLO-INTERACAO.md#resposta-obtida-no-n8n-evidência).

![PRINT 4 - Resposta da análise de segurança no n8n](evidencias/04-resposta-agente.png)

**[PRINT 5]** Teste de memória: na mesma sessão, o agente resume corretamente o SEC-01 (injeção SQL) citado na resposta anterior, em 21s. O Simple Memory aparece com 2 itens.

![PRINT 5 - Teste de memória](evidencias/05-teste-memoria.png)

**[PRINT 6]** Aba **Executions**: as 2 execuções em *Succeeded* (análise e memória). As 4 em vermelho são as tentativas anteriores à correção da Base URL (veja [Problemas comuns](#ai-agent-cannot-read-properties-of-undefined-reading-message)).

![PRINT 6 - Aba Executions do n8n](evidencias/06-executions.png)

**[PRINT 7]** Chat no workflow final, com os 2 gatilhos: o agente responde qual é o seu papel e, na mensagem seguinte, repete a pergunta anterior ("Qual é o meu papel no CodeGuardian AI?"). O painel do Simple Memory mostra o histórico salvo, o que prova que a memória do chat continua funcionando com a nova chave de sessão.

![PRINT 7 - Chat e memória no workflow final](evidencias/07-chat-workflow-final.png)

> O modelo de 3B parâmetros é pequeno. A resposta pode ser menos completa que a "resposta esperada" do `EXEMPLO-INTERACAO.md`. Um modelo maior, como o `llama-3.1-8b-instruct`, melhora a qualidade, mas fica mais lento num notebook de 16 GB.

### 7.1 Testar o gatilho do orquestrador (sub-workflow)

Este teste simula o Quality Orchestrator AI chamando o Security Analyst:

1. Confira se o workflow está **Published** (seção 6, item 7).
2. Crie um workflow novo com dois nós: **Manual Trigger** → **Execute Workflow** (*Execute Sub-workflow*).
3. No **Execute Workflow**: *Source* = **Database**, *Workflow* = **CodeGuardian AI - Security Analyst** (From list). Em *Workflow Inputs*, preencha **`mensagem`** com o texto do briefing.
4. Clique em **Execute workflow**. Depois de 1 a 3 minutos, o nó devolve um item com o campo **`output`**, que é a resposta do agente.

Resultado do teste em 30/11/2026: sucesso em 155s. O gatilho recebeu só o campo `mensagem`, a memória começou vazia (sessão nova) e a resposta voltou no campo `output`.

### 7.2 Como testar o agente com o `app_pedidos.py`

A pasta [`teste/`](teste/) tem um código de teste com **14 falhas de segurança plantadas**:

| Arquivo | Para que serve |
|---|---|
| [`teste/app_pedidos.py`](teste/app_pedidos.py) | API de pedidos (Python + Flask) com as falhas. **É o que vai para o agente** |
| [`teste/GABARITO.md`](teste/GABARITO.md) | Lista das 14 falhas, onde estão e o nível esperado. **Nunca envie ao agente**: é só para você conferir |
| [`teste/workflow-teste-app-pedidos.json`](teste/workflow-teste-app-pedidos.json) | Workflow pronto (**Manual Trigger → Execute Workflow**) que manda o `app_pedidos.py` no campo `mensagem`, como o orquestrador faria |
| [`teste/RESULTADOS.md`](teste/RESULTADOS.md) | Respostas obtidas antes e depois do ajuste do prompt (02/12/2026) |

**Opção A: pelo workflow de teste (recomendado, simula o orquestrador)**
1. Importe: `n8n import:workflow --input=teste/workflow-teste-app-pedidos.json`.
2. Confira se o Security Analyst está **Published** (seção 6, item 7).
3. Abra **CodeGuardian AI - Teste Security Analyst com app_pedidos** e clique em **Execute workflow**.
4. Espere de 2 a 5 minutos e abra a saída do nó **Chamar Security Analyst**. A resposta está no campo `output`.

**Opção B: pelo chat**
1. Abra o chat do Security Analyst numa **conversa nova**, sem mensagens anteriores, porque a memória mistura a conversa antiga com a análise (veja *Problemas comuns*).
2. Escreva "Analise a segurança do código abaixo." e cole o conteúdo do `app_pedidos.py` logo depois.

**Como conferir com o gabarito**

Abra o `GABARITO.md` e marque cada falha que o agente citou **no lugar certo** (rota ou função). Confira também:
- se a resposta veio nos 5 blocos, com IDs `SEC-01`... e níveis CRÍTICO/ALTO/MÉDIO/BAIXO;
- se ele **não escreveu código**;
- se a injeção de SQL apareceu em `/login` ou `/busca` (no `/cadastro` não há injeção, porque a consulta usa `?`).

Resultados de 02/12/2026 com o `llama-3.2-3b-instruct`:

| Prompt | Falhas certas (de 14) | 5 blocos e IDs SEC | Escreveu código | Tempo |
|---|---|---|---|---|
| Original (chat com memória antiga) | ~3, sem a injeção de SQL | ❌ | ✅ sim, repetindo a injeção de SQL | 2min50s |
| Original (direto no LM Studio, sem memória) | ~3 | ❌ | não | 191s |
| Otimizado, direto no LM Studio | **9** | ✅ | não | 195s |
| Otimizado, pelo n8n (workflow de teste) | **5 a 6** | ✅ | não | 149s |

Com o mesmo prompt, o modelo de 3B **varia de uma execução para outra** (de 5 a 9 falhas). Os detalhes estão em [`teste/RESULTADOS.md`](teste/RESULTADOS.md) e na pergunta 3 do [`CURIOSIDADES.md`](CURIOSIDADES.md).

---

## Migrar para a máquina central

Checklist para levar o Security Analyst do notebook para a máquina central da equipe.

### 1. Conferir as versões
```powershell
node -v          # 20 ou superior (testado com 24)
n8n --version    # testado com 2.49.x
```
O workflow usa nós do **n8n 2.x** (AI Agent v3.1, Chat Trigger v1.5, OpenAI Chat Model v1.3). Em n8n 1.x a importação falha ou os nós aparecem com "?". Se a máquina central estiver em outra versão principal (ex.: n8n 3.0), abra *Settings → Migration Report* antes de importar e teste tudo de novo.

### 2. LM Studio e modelo
1. Instale o LM Studio e baixe o modelo **`llama-3.2-3b-instruct`** (seção 1).
2. Em **Developer → Local Server**, carregue o modelo (*READY*) e ligue o servidor (*Running*).
3. Teste: `curl.exe http://127.0.0.1:1234/v1/models` deve listar `llama-3.2-3b-instruct`.

> Se o LM Studio rodar em **outro computador** da rede, troque `127.0.0.1` pelo IP dessa máquina na Base URL e ative *Serve on Local Network* nas configurações do servidor do LM Studio.

### 3. Exportar do notebook (só quando houver mudança)
O arquivo `workflow-security-analyst.json` desta pasta já é a versão final. Se o workflow mudar no n8n, exporte de novo:
```powershell
n8n export:workflow --id=SGyLFKuCUSlsz1eS --output=workflow-security-analyst.json
```
Depois, **apague do arquivo** o bloco `"credentials"` do nó OpenAI Chat Model e o bloco `"shared"`, que traz o nome e o e-mail do dono, antes de enviar ao repositório.

### 4. Importar na máquina central
Dentro da pasta `security-analyst` do repositório:
```powershell
n8n import:workflow --input=workflow-security-analyst.json
```
O arquivo carrega o id `SGyLFKuCUSlsz1eS`. Na máquina central o workflow fica com o mesmo id, e importar de novo **atualiza** o workflow em vez de duplicar.

### 5. Recriar a credencial
Credenciais **não** vão no arquivo. Na máquina central, crie a credencial (seção 6):
- **Tipo:** OpenAI API, nome sugerido **OpenAI account**
- **API Key:** `lm-studio`
- **Base URL:** `http://127.0.0.1:1234/v1` (com o `/v1`)

Selecione a credencial no nó **OpenAI Chat Model**, salve e clique em **Publish**.

### 6. Como o orquestrador chama este agente
No workflow do **Quality Orchestrator AI**, use o nó **Execute Workflow** (ou a ferramenta **Call n8n Workflow Tool**, se o orquestrador for um AI Agent):

| Campo | Valor |
|---|---|
| Source | Database |
| Workflow | **CodeGuardian AI - Security Analyst** (id `SGyLFKuCUSlsz1eS`) |
| Entrada | **`mensagem`** (texto): o briefing ou a pergunta para o Security Analyst |
| Saída | **`output`** (texto): a resposta nos 5 blocos (Leitura do contexto, Riscos e controles, Pontos para outros agentes, LGPD, Perguntas em aberto) |
| Wait for sub-workflow completion | ligado (a resposta leva de 1 a 3 minutos com o modelo de 3B) |

Exemplo do conteúdo de `mensagem`: o bloco "Mensagem do Quality Orchestrator AI" do [`EXEMPLO-INTERACAO.md`](EXEMPLO-INTERACAO.md).

> Os dois workflows precisam ser do **mesmo dono** na máquina central. A configuração *This workflow can be called by* = *workflows from the same owner* bloqueia chamadas de fora.

### 7. Teste final na máquina central
- [ ] Chat do n8n responde (seção 7)
- [ ] Chamada pelo orquestrador ou pelo workflow de teste devolve `output` (seção 7.1)
- [ ] Aba Executions sem erros

---

## Rodar com Ollama (em vez do LM Studio)

Se o grupo escolher o Ollama na máquina central, use [`workflow-security-analyst-ollama.json`](workflow-security-analyst-ollama.json). É o mesmo agente (mesmo prompt, memória, gatilhos, **mesmo id e nome**), só que com o nó **Ollama Chat Model** no lugar do OpenAI Chat Model. O orquestrador não precisa mudar nada.

> ⚠️ Esta versão ainda **não foi testada** com o Ollama (ele não estava instalado no notebook de desenvolvimento). Depois de importar, rode o teste da seção 7.2.

1. Instale o Ollama e baixe o modelo: `ollama pull llama3.2:3b`.
2. Importe: `n8n import:workflow --input=workflow-security-analyst-ollama.json`. Como o id é o mesmo, ele **substitui** a versão do LM Studio, se ela já estiver nesse n8n.
3. No nó **Ollama Chat Model**, crie a credencial **Ollama** com a Base URL `http://127.0.0.1:11434` (**sem** `/v1`).
4. Confira as opções do nó: **Context Length = 8192**, **Num Predict = 1500**, **Temperature = 0.1**.
5. Publique o workflow (**Publish**).

**Por que o Context Length é crítico:** o padrão do Ollama é de 2048 ou 4096 tokens, dependendo da versão. Uma análise de código usa de 3.000 a 4.500 (prompt + código + memória + resposta). Quando não cabe, o Ollama **corta o começo sem avisar**, e o começo é o System Message. O agente esquece as regras e a persona, mas o n8n mostra tudo verde.

## Exemplo de orquestração em fluxo fixo

[`integracao/workflow-exemplo-orquestracao.json`](integracao/workflow-exemplo-orquestracao.json) mostra um jeito simples e confiável de o orquestrador chamar os agentes: um **fluxo fixo**, em que um nó chama cada agente em sequência, em vez de deixar um AI Agent "decidir" quando chamar (modelos de 3B erram muito no uso de ferramentas).

```
Chat ou Manual Trigger → Preparar briefing → Security Analyst → Juntar respostas
```

- **Preparar briefing:** guarda o texto do chat no campo `briefing`. Com o Manual Trigger, usa o briefing de exemplo das clínicas veterinárias.
- **Security Analyst:** nó *Execute Workflow* que envia o briefing no campo `mensagem`.
- **Juntar respostas:** monta o relatório em Markdown com o `output` de cada agente.
- Uma nota amarela no próprio workflow explica como encaixar os outros 6 agentes: duplicar o nó, trocar o workflow e acrescentar a seção no relatório.

Testado em 02/12/2026: sucesso em 132s, com o relatório montado. Para usar: `n8n import:workflow --input=integracao/workflow-exemplo-orquestracao.json`, depois abra o workflow e clique em **Execute workflow** ou use o chat.

## Problemas comuns

### AI Agent: `Cannot read properties of undefined (reading 'message')`

> **Em linguagem simples:** o n8n estava batendo na "porta errada" do LM Studio. O endereço configurado na credencial estava sem o final **`/v1`**. O LM Studio não achou a página pedida, mas, em vez de avisar o erro, respondeu "ok" com uma resposta **vazia**. O n8n acreditou que estava tudo certo, foi ler o texto da resposta, não encontrou nada e quebrou com esse erro.
>
> **Como foi resolvido (30/11/2026):** corrigimos a Base URL da credencial para `http://127.0.0.1:1234/v1` e **salvamos**. O erro sumiu na hora. O workflow em si não tinha defeito. Para evitar outros problemas com o servidor local, também deixamos fixos no workflow: *Use Responses API* desligado, streaming desligado no AI Agent e o chat respondendo só quando o agente termina (*Response Mode: When Last Node Finishes*).
>
> **Como descobrimos:** o LM Studio respondia normalmente quando chamado direto (teste com `curl`), então o problema estava no caminho entre os dois. O log do LM Studio mostrou os pedidos do n8n chegando sem o `/v1`.

**Detalhes técnicos**

**Sintoma:** o AI Agent falha em cerca de 35 ms com `TypeError: Cannot read properties of undefined (reading 'message')`. O nó **OpenAI Chat Model** fica verde, mas retorna `generations` vazio (`completionTokens: 0`).

**Causa:** a **Base URL da credencial está sem o `/v1`** (ex.: `http://127.0.0.1:1234`). O n8n chama `POST /chat/completions` em vez de `POST /v1/chat/completions`. O LM Studio não reconhece a rota, mas **responde HTTP 200 mesmo assim**, com um corpo sem `choices`. O n8n trata isso como sucesso e o agente quebra ao ler `choices[0].message`. A pista fica no log do LM Studio (*Developer → Local Server → Server Logs* ou `%USERPROFILE%\.lmstudio\server-logs`):
```
Received request: POST to /chat/completions ...
[ERROR] Unexpected endpoint or method. (POST /chat/completions). Returning 200 anyway
```
Streaming, versão dos nós e headers **não** são a causa: com a URL errada o erro aparece com ou sem streaming.

**Solução:** abra a credencial **OpenAI account** e corrija a Base URL para `http://127.0.0.1:1234/v1`. Depois clique em **Save**: editar o campo sem salvar não muda nada. Recarregue a página do n8n (F5) e teste de novo. Para conferir se o LM Studio responde sozinho:
```powershell
curl.exe http://127.0.0.1:1234/v1/chat/completions -H "Content-Type: application/json" -d "{\"model\":\"llama-3.2-3b-instruct\",\"messages\":[{\"role\":\"user\",\"content\":\"Diga oi\"}]}"
```

### Erro 404 / "Use Responses API"
O nó OpenAI Chat Model 1.3 vem com **Use Responses API** ligado por padrão, e isso faz o n8n usar o endpoint `/v1/responses`. Com o LM Studio, deixe essa opção **desligada** (o workflow já vem assim).

### `ECONNREFUSED 127.0.0.1:1234` ou "Connection refused"
O servidor do LM Studio está desligado. Abra o LM Studio → **Developer → Local Server** → ligue o servidor (*Status: Running*) e carregue o modelo.

### "Model not found" / `model_not_found`
O nome do modelo no nó precisa ser **idêntico** ao `id` que aparece em `curl.exe http://127.0.0.1:1234/v1/models`. Confira também se o modelo está carregado (**READY**) no LM Studio.

### `localhost` não funciona, mas `127.0.0.1` funciona
Em algumas máquinas, `localhost` é resolvido para IPv6 (`::1`) e o LM Studio escuta só em IPv4. Use `http://127.0.0.1:1234/v1` na credencial.

### Resposta demora muito ou dá timeout
Modelos locais são lentos em notebook. Feche outros programas pesados. No LM Studio, ative a GPU (*GPU offload*) se houver placa de vídeo. Se a resposta sair cortada, aumente o *Context Length* do modelo (ex.: 8192).

### O agente responde em inglês ou sai do formato
Isso é limitação do modelo pequeno. Confira se o System Message é a "Versão otimizada para modelos pequenos" do `PROMPT.md` e se a temperatura está em 0.1. Repetir a pergunta ou usar um modelo maior costuma resolver.

### O agente começa com "Olá!", fica informal ou escreve código
Geralmente a **memória misturou uma conversa antiga**. Se o chat começou com um "olá" e o agente respondeu de forma informal, essa troca vai junto para o modelo na mensagem seguinte, e um modelo pequeno imita o tom dela. Para cada análise nova, abra uma **conversa nova** no chat ou use o workflow de teste (seção 7.2), que sempre começa com a memória vazia. Confira também se o System Message é a versão otimizada, que proíbe código já na primeira regra.

### `sqlite3` / "Could not locate the bindings file" ao iniciar o n8n
Os scripts de instalação foram bloqueados pelo npm. Reinstale com `--allow-scripts` (veja a seção 3).

### Porta 5678 já em uso
Já existe um n8n aberto. Use a janela que já está rodando ou feche-a (Ctrl+C) antes de rodar `n8n start` de novo.

### Importei o workflow de novo e apareceu uma cópia duplicada
O `import:workflow` cria um workflow novo quando o JSON não tem `id`. O arquivo atual tem o id `SGyLFKuCUSlsz1eS`, então importar de novo **atualiza** o workflow existente. Se uma cópia antiga ficou para trás, apague-a na lista de workflows e confira a credencial no nó OpenAI Chat Model.

### Orquestrador: `Workflow is not active and cannot be executed`
O Security Analyst não está publicado. No n8n 2.x, um sub-workflow só pode ser chamado por outro workflow depois de **publicado**. Abra o workflow e clique em **Publish**, ou rode `n8n publish:workflow --id=SGyLFKuCUSlsz1eS`. Se o n8n estiver aberto, a mudança é aplicada em alguns segundos.

### Simple Memory: `No session ID found`
Aparece quando a memória espera o `sessionId` do chat, mas a chamada veio do orquestrador, que não envia esse campo. O workflow já vem configurado para isso (*Session ID* = *Define below*, com `{{ $json.sessionId || 'orquestrador-' + $execution.id }}`). Se o erro voltar, confira esse campo no nó Simple Memory.

### Agente responde "Não entendi" ou vazio quando chamado pelo orquestrador
O campo enviado precisa se chamar exatamente **`mensagem`**, em minúsculas e sem acento. Confira em *Workflow Inputs* no nó Execute Workflow do orquestrador. O AI Agent lê `{{ $json.chatInput || $json.mensagem }}`.

### Chat de produção devolve 404 (`/webhook/.../chat`)
Isso é esperado. Com *Make Chat Publicly Available* desligado, o chat só funciona pelo botão **Open chat** do editor. Não ligue essa opção sem autenticação: ela deixaria o agente aberto para qualquer pessoa na rede. O orquestrador não precisa dela, porque usa o sub-workflow.

### `n8n execute`: "Task Broker's port 5679 is already in use"
Acontece ao rodar um workflow pela linha de comando enquanto o `n8n start` está aberto. Use outra porta só para o comando:
```powershell
$env:N8N_RUNNERS_BROKER_PORT = '5690'; n8n execute --id=<id-do-workflow>
```
