# Curiosidades: parte do Security Analyst

> Anotações do desenvolvimento individual, antes da execução com a equipe. As respostas finais da equipe estão em [`CURIOSIDADES.md`](../../CURIOSIDADES.md).

## 1. Como o papel e a personalidade do agente influenciaram as decisões finais?
A persona metódica e não alarmista fez o agente classificar cada risco por probabilidade e impacto antes de recomendar algo. Assim, a equipe concentrou esforço nos riscos CRÍTICOS e ALTOS (controle de acesso, pagamento, senhas) e aceitou adiar os de nível menor para depois do MVP. A visão de "pensar como atacante" trouxe para a conversa riscos que os outros agentes não levantaram, como um tutor acessar dados de outro só trocando um número na requisição.

## 2. Houve conflitos entre os agentes? Como o orquestrador poderia resolvê-los?
Conflitos prováveis para este agente:
- **Com o DevOps Engineer:** análises de segurança bloqueando o pipeline contra a velocidade de entrega. Solução: bloquear só achados críticos e altos, com os demais virando alerta e tarefa.
- **Com o Requirements Reviewer ou o cliente:** coletar mais dados (como o CPF) contra a minimização exigida pela LGPD. Solução: o orquestrador pede a justificativa de uso de cada dado e corta o que não tiver.
- **Com o Test Strategist:** prazo para o teste de segurança antes do lançamento. Solução: priorizar os testes de permissão automatizados e fazer o teste manual completo antes da produção.

Regra geral sugerida para o orquestrador: risco CRÍTICO ou ALTO não é negociável no MVP, e o resto entra num plano com prazo.

## 3. Riscos se este agente estivesse mal configurado
- **Sem a regra "não escreve código":** pode gerar exemplos de exploração de falhas, o que é perigoso e foge da proposta do projeto.
- **Alarmista demais (sem matriz de risco):** trata tudo como crítico, trava o projeto e faz a equipe ignorar seus alertas.
- **Permissivo demais:** deixa passar falhas básicas (senha sem proteção, dados sem criptografia), com risco de vazamento e multa pela LGPD.
- **Sem limite de escopo:** passa a redesenhar a arquitetura ou definir o pipeline, duplicando decisões de outros agentes.
- **Sem considerar a LGPD:** o sistema sai tecnicamente seguro, mas irregular perante a lei.
- **Sem formato de saída fixo:** o Metrics Agent não consegue consolidar os riscos no relatório final.
- **Sem pedir confirmação de suposições:** assume que não há dado sensível quando há, e subestima os riscos.

> Cada membro responde por seu agente. Esta seção cobre só o Security Analyst.

### Teste prático: o que aconteceu com o agente "mal configurado para o modelo"
Em 02/12/2026 testamos o agente com o `teste/app_pedidos.py`, uma API com **14 falhas de segurança plantadas** (lista em `teste/GABARITO.md`, que nunca foi enviada ao modelo). O modelo foi sempre o mesmo, o `llama-3.2-3b-instruct`.

**Antes do ajuste** (prompt completo, temperatura 0.3, chat com um "olá" anterior na memória), o agente mostrou na prática vários riscos desta lista:
- Achou só **~3 das 14 falhas** e **não achou a injeção de SQL**, a mais grave.
- **Escreveu código**, o que o prompt proíbe, e o "código corrigido" **repetia a injeção de SQL**. Quem copiasse a sugestão continuaria vulnerável. É o risco "sem a regra 'não escreve código'" acontecendo, só que pior: a regra existia, mas o modelo não a obedeceu.
- Ignorou o formato de 5 blocos, os IDs `SEC-01` e os níveis, então o Metrics Agent não teria como consolidar.
- Começou com "Olá!" e tom informal, fora da persona Rafael Duarte, porque copiou o tom da conversa anterior guardada na memória.

**Depois do ajuste** (prompt otimizado para modelo pequeno, com as regras no começo e repetidas no fim, checklist de 14 itens e exemplo de um item; temperatura 0.1; memória menor; teste com a memória vazia):

| Critério | Antes | Depois |
|---|---|---|
| Falhas certas, de 14 | ~3 | **9** direto no LM Studio · **5 a 6** pelo n8n |
| Injeção de SQL | não achou | achou, mas nem sempre na rota certa |
| Escreveu código | sim | **não** |
| 5 blocos, IDs SEC e níveis | não | **sim** |
| Persona e tom formal | não | **sim** |
| Tempo | 2min50s | 2min30s a 3min15s |

**Lições:**
- **Uma regra no prompt não garante o comportamento.** O agente "mal configurado" não precisa de uma regra faltando: basta o prompt não caber no que o modelo consegue seguir. O prompt precisa ser escrito **para o modelo que vai rodar**.
- **Memória também configura o agente.** Uma conversa antiga ("olá") mudou o tom e o formato da análise seguinte. Por isso cada chamada do orquestrador usa uma sessão nova.
- **Com 3B, as regras de comportamento ficaram estáveis, mas a profundidade da análise não.** O mesmo prompt achou de 5 a 9 falhas em execuções diferentes, e falhas que exigem entender a lógica (uma rota de admin sem nenhuma checagem, erro interno exposto, validação de entrada) quase sempre escaparam. Um modelo maior (7B a 8B ou mais) tende a achar mais falhas, com mais consistência e no lugar certo, mas é mais lento e pede mais memória. A troca fica para quando soubermos a configuração da máquina central.
- **Para o orquestrador:** como o resultado varia, vale tratar a análise de código do Security Analyst como **ponto de partida**, não como auditoria completa, e registrar no relatório final que ela foi feita por um modelo pequeno.

Respostas completas e conferência item por item: [`teste/RESULTADOS.md`](teste/RESULTADOS.md).

## 4. Melhorias para a coordenação multiagente
- Matriz de risco única (probabilidade × impacto), que dá uma linguagem comum para o orquestrador decidir conflitos.
- IDs padronizados (SEC-01...) com critério de verificação, que permitem ao Metrics Agent medir o que foi atendido.
- Seção "Pontos para outros agentes", que transforma riscos em tarefas para quem é responsável.
- Sugestão para a equipe: todos os agentes adotarem o mesmo esqueleto de 5 blocos, cada um com seu prefixo (REQ-, ARQ-, CPA-, TST-, DEV-, SEC-).

### O que aprendemos ao colocar o agente para rodar no n8n
- **Um erro "silencioso" quebra a cadeia inteira.** O agente falhava com `Cannot read properties of undefined (reading 'message')`. A causa era só o endereço do LM Studio sem o final `/v1` na credencial. O servidor respondia "ok" com uma resposta vazia, o nó do modelo ficava verde e o erro só aparecia no agente. Num sistema multiagente, esse tipo de falha se espalha: o orquestrador receberia uma resposta vazia e o Metrics Agent consolidaria um relatório sem a parte de segurança. **Melhoria:** o orquestrador deve tratar resposta vazia, ou fora do formato de 5 blocos, como **erro** e pedir de novo, em vez de seguir em frente.
- **Diagnosticar por camadas economiza tempo.** Testamos primeiro o LM Studio sozinho (`curl`), depois o cliente que o n8n usa, e por último o workflow. Isso mostrou que o problema estava na configuração, não no modelo nem no prompt. **Melhoria:** cada membro documenta no seu `COMO-RODAR.md` um teste rápido de cada camada (modelo, credencial, workflow).
- **Configuração fica fora do arquivo do workflow.** O JSON do workflow vai para o repositório sem credenciais. Endereço e chave são recriados em cada máquina. Isso evita vazar segredos, mas exige um checklist de migração. Foi o que fizemos na seção "Migrar para a máquina central".
- **Modelo pequeno segue a ideia, não o detalhe.** O `llama-3.2-3b-instruct` respondeu dentro do papel, mas pulou regras de formato (nível do risco, ordem dos blocos). **Melhoria:** o orquestrador valida o formato da resposta e o Metrics Agent registra quando um agente não cumpriu o esqueleto.

### Padronização proposta: todo agente é um "sub-workflow com entrada `mensagem`"
Para o Quality Orchestrator AI chamar os 7 agentes do mesmo jeito, propomos que **todos** sigam o mesmo contrato:

| Item | Padrão |
|---|---|
| Gatilho | **When Executed by Another Workflow**, com **um campo de texto `mensagem`** |
| Gatilho extra (opcional) | **When chat message received**, para testes manuais pelo chat do n8n |
| Prompt do AI Agent | `{{ $json.chatInput \|\| $json.mensagem }}`, que funciona com os dois gatilhos |
| Saída | Campo **`output`** com o texto no esqueleto de 5 blocos e IDs com o prefixo do agente |
| Memória | Sessão nova por chamada do orquestrador, para um briefing não contaminar o outro. O contexto necessário vai dentro da `mensagem` |
| Nome do workflow | `CodeGuardian AI - <Nome do Agente>` |
| Publicação | Workflow **publicado** (no n8n 2.x, sub-workflow não publicado não pode ser chamado) |
| Credencial | Mesma credencial do LM Studio em todos (`Base URL` com `/v1`), recriada na máquina central e nunca salva no repositório |

Vantagens:
- O orquestrador chama qualquer agente com o mesmo nó, ou a mesma ferramenta *Call n8n Workflow Tool*, mudando só o nome do workflow.
- Dá para trocar, testar ou corrigir um agente sem mexer nos outros.
- Cada agente pode ser testado isoladamente pelo chat.
- A migração para a máquina central vira um procedimento único para todos: importar o JSON, recriar a credencial e publicar.

O Security Analyst já segue esse contrato. O workflow `CodeGuardian AI - Security Analyst` recebe `mensagem` e devolve `output`, e foi testado com sucesso em 30/11/2026 (veja [`COMO-RODAR.md`](COMO-RODAR.md#migrar-para-a-máquina-central)).
