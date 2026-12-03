# Resultados do teste com o `app_pedidos.py`

Testes de 02/12/2026 com o modelo `llama-3.2-3b-instruct` no LM Studio. O gabarito (`GABARITO.md`) **não** foi enviado ao modelo em nenhum teste. Como reproduzir: `COMO-RODAR.md`, seção 7.2.

## Conferência com o gabarito

"✅" = citou a falha no lugar certo; "⚠️" = citou a falha no lugar errado ou de forma vaga; "❌" = não citou.

| # | Falha do gabarito | Antes (chat do n8n) | Otimizado, direto no LM Studio | Otimizado, pelo n8n |
|---|---|---|---|---|
| 1 | Injeção de SQL (`/login`, `/busca`) | ❌ e repetiu a falha no "código corrigido" | ⚠️ apontou `/cadastro`, que é seguro | ✅ `/login` |
| 2 | Senha em texto puro | ⚠️ confundiu com o log | ✅ | ✅ |
| 3 | Cartão de crédito no banco | ❌ | ✅ | ✅ |
| 4 | `/admin/excluir_usuario` sem autenticação | ⚠️ "a API não tem autenticação" | ❌ | ❌ |
| 5 | IDOR em `/pedido/<id>` | ❌ | ✅ | ✅ |
| 6 | `?admin=1` em `/admin/estoque` | ❌ | ✅ | ⚠️ chamou de "sem checagem" |
| 7 | Segredos no código | ✅ token de pagamento | ✅ | ❌ |
| 8 | XSS em `/busca` | ❌ | ✅ | ❌ |
| 9 | Dados sensíveis no log | ⚠️ | ✅ | ❌ |
| 10 | Debug ligado e aberto na rede | ❌ | ✅ | ❌ |
| 11 | Erro interno exposto | ❌ | ❌ | ❌ |
| 12 | Sem limite de tentativas de login | ❌ | ❌ | ❌ |
| 13 | Entrada sem validação | ❌ | ❌ | ❌ |
| 14 | LGPD | ❌ | ✅ (bloco 4) | ✅ (bloco 4) |
| | **Total certo** | **~1 a 3** | **9** | **5 (6 com o item 6)** |
| | Formato de 5 blocos, IDs SEC e níveis | ❌ | ✅ | ✅ |
| | Escreveu código | ✅ **sim** | não | não |
| | Tempo | 2min50s | 195s | 149s |

**Conclusão:** o prompt otimizado resolveu as regras de comportamento (persona, formato, IDs, níveis e nenhum código) de forma estável. A quantidade de falhas encontradas melhorou, mas **oscila** entre execuções (de 5 a 9 de 14), e as falhas que pedem ler a lógica do código (rota de admin sem nenhuma checagem, erro exposto, validação) quase sempre escapam. Esse é o limite do modelo de 3B, e não do prompt: veja a pergunta 3 do `CURIOSIDADES.md`.

## Resposta ANTES do ajuste (chat do n8n, prompt original, memória com um "olá" anterior)

> Olá! Vamos analisar o código da API do Sistema de Pedidos e Estoque.
> 
> **Observações iniciais**
> 
> * A API utiliza Flask como framework e SQLite como banco de dados.
> * O código parece ser bem estruturado, mas há algumas coisas que podem ser melhoradas para aumentar a segurança e a eficiência.
> 
> **Segurança**
> 
> * A senha do administrador é armazenada em texto plano no arquivo `app.log`. Isso é um grande erro de segurança. As senhas devem ser armazenadas hashadas.
> * O token de pagamento é armazenado em texto plano no código. Isso também é um erro de segurança. Os tokens de pagamento devem ser gerados aleatoriamente e armazenados em uma tabela separada.
> * A API não utiliza autenticação ou autorização para os usuários. Isso significa que qualquer pessoa pode acessar a API e realizar operações sem necessidade de autenticação.
> 
> **Riscos**
> 
> * O risco mais grave é o acesso não autorizado à API. Se um usuário consegue acessar a API, ele pode realizar operações que afetam o sistema.
> * Outro risco é o vazamento de dados sensíveis, como informações de pagamento ou detalhes de usuários.
> 
> **Controles recomendados**
> 
> * Implemente autenticação e autorização para os usuários. Isso pode ser feito utilizando tokens JSON Web (JWT) ou outros mecanismos de autenticação.
> * Armazene as senhas hashadas em uma tabela separada, como a tabela `senha`.
> * Utilize um sistema de gerenciamento de tokens de pagamento para armazenar e gerenciar os tokens de pagamento.
> * Implemente controles de acesso para garantir que apenas os usuários autorizados possam acessar as operações da API.
> 
> **Exemplo de código**
> 
> Aqui está um exemplo de como você pode implementar autenticação e autorização utilizando JWT:
> ```python
> import jwt
> 
> def gerar_token(usuario_id):
>     token = jwt.encode({"usuario_id": usuario_id}, "secret_key", algorithm="HS256")
>     return token
> 
> @app.route("/login", methods=["POST"])
> def login():
>     usuario = request.form["usuario"]
>     senha = request.form["senha"]
>     con = conectar()
>     sql = f"SELECT id, nome FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
>     resultado = con.execute(sql).fetchone()
>     if resultado:
>         token = gerar_token(resultado[0])
>         return jsonify({"token": token})
>     return jsonify({"erro": "Usuário ou senha inválidos"}), 401
> ```
> E aqui está um exemplo de como você pode implementar controles de acesso para garantir que apenas os usuários autorizados possam acessar as operações da API:
> ```python
> @app.route("/admin/estoque", methods=["POST"])
> def ajustar_estoque():
>     if request.headers.get("Authorization") != "Bearer token_valido":
>         return jsonify({"erro": "Acesso negado"}), 403
>     con = conectar()
>     con.execute(
>         "UPDATE produtos SET estoque = ? WHERE id = ?",
>         (request.form["quantidade"], request.form["produto_id"]),
>     )
>     con.commit()
>     return jsonify({"mensagem": "Estoque atualizado"})
> ```
> Esses são apenas exemplos e você deve adaptá-los às suas necessidades específicas. Além disso, é importante lembrar que a segurança é um processo contínuo e que você deve estar sempre atento ao melhoramento da sua API para evitar riscos de segurança.

## Resposta DEPOIS do ajuste: direto no LM Studio (melhor resultado, 9 de 14)

> ### 1. Leitura do contexto
> O sistema é uma API de pedidos e estoque, utilizando Flask como framework e SQLite como banco de dados. Ele protege os dados de usuários com senhas salvas em texto puro, o que é um risco de CRÍTICO.
> 
> ### 2. Riscos e controles
> - **SEC-01 · Injeção de SQL** — Nível: CRÍTICO
>   Onde: rota /cadastro Correção: usar consultas parametrizadas.
> - **SEC-02 · Senha sem hash** — Nível: CRÍTICO
>   Onde: rota /login Correção: armazenar senhas com algoritmos de hashing adequados.
> - **SEC-03 · Cartão de crédito ou CPF guardado no banco** — Nível: CRÍTICO
>   Onde: rota /cadastro Correção: não armazenar dados sensíveis como cartões de crédito ou CPF.
> - **SEC-04 · Rota de admin sem nenhuma checagem de login** — Nível: CRÍTICO
>   Onde: rota /admin/estoque Correção: implementar autenticação e autorização para a rota de admin.
> - **SEC-05 · IDOR (Inconsistent Data Retrieval)** — Nível: ALTO
>   Onde: rota /pedido Correção: verificar se o pedido pertence ao usuário logado antes de exibir os detalhes do pedido.
> - **SEC-06 · Permissão burlável** — Nível: ALTO
>   Onde: rota /admin/estoque Correção: remover parâmetros de admin da URL para evitar acesso não autorizado.
> - **SEC-07 · Segredo no código** — Nível: ALTO
>   Onde: arquivo app.py Correção: remover a chave secreta do código.
> - **SEC-08 · XSS (Cross-Site Scripting)** — Nível: ALTO
>   Onde: rota /busca Correção: usar template engine para renderizar HTML seguro.
> - **SEC-09 · Dado sensível em log** — Nível: ALTO
>   Onde: arquivo app.log Correção: remover dados sensíveis do log.
> - **SEC-10 · Debug ligado e aberto na rede** — Nível: ALTO
>   Onde: arquivo app.py Correção: desativar o debug em produção.
> 
> ### 3. Pontos para outros agentes
> Ponto para o Test Strategist: Implementar testes de segurança mais rigorosos, incluindo testes de injeção de SQL e XSS.
> Ponto para o DevOps Engineer: Desenvolver uma estrutura de deploy mais robusta para garantir a segurança do sistema em produção.
> Ponto para o Code Practices Advisor: Implementar práticas de codificação mais seguras, como o uso de consultas parametrizadas e algoritmos de hashing adequados.
> 
> ### 4. Conformidade (LGPD)
> O sistema não está em conformidade com a Lei Geral de Proteção de Dados (LGPD), pois armazena dados sensíveis como CPF e cartões de crédito sem o consentimento do usuário.
> 
> ### 5. Perguntas em aberto
> - Como podemos garantir que os dados dos usuários sejam protegidos contra acessos não autorizados?
> - Quais são as melhores práticas para implementar autenticação e autorização no sistema?
> - Como podemos melhorar a segurança do sistema em produção?

## Resposta DEPOIS do ajuste: pelo n8n (workflow de teste, 5 a 6 de 14)

> ### 1. Leitura do contexto
> O sistema é uma API de pedidos e estoque, utilizando Flask como framework e SQLite como banco de dados. O sistema é projetado para lidar com login, cadastro, pedidos, busca de produtos e ajuste do estoque.
> 
> ### 2. Riscos e controles
> 
> - **SEC-01 · Injeção de SQL** — Nível: CRÍTICO
>   Onde: rota /login Correção: usar consultas parametrizadas.
>   Verificar: testar o login com entrada maliciosa.
> 
> - **SEC-02 · Senha sem hash** — Nível: CRÍTICO
>   Onde: rota /cadastro Correção: armazenamento de senhas com algoritmo de hash.
>   Verificar: verificar a implementação do algoritmo de hash.
> 
> - **SEC-03 · Cartão de crédito ou CPF guardado no banco** — Nível: CRÍTICO
>   Onde: rota /cadastro Correção: não armazenar dados sensíveis no banco.
>   Verificar: verificar a implementação para não armazenar cartões de crédito ou CPF.
> 
> - **SEC-04 · Rota de admin sem nenhuma checagem de login** — Nível: CRÍTICO
>   Onde: rota /admin/estoque Correção: implementar autenticação e autorização.
>   Verificar: verificar a implementação da autenticação e autorização.
> 
> - **SEC-05 · IDOR (Inconsistent Data Retrieval)** — Nível: ALTO
>   Onde: rota /pedido/<int:pedido_id> Correção: verificar a integridade dos dados.
>   Verificar: verificar a implementação para garantir a integridade dos dados.
> 
> ### 3. Pontos para outros agentes
> 
> Ponto para o Test Strategist: é importante realizar testes de segurança para identificar vulnerabilidades no sistema.
> 
> Ponto para o DevOps Engineer: é necessário implementar medidas de segurança para proteger os dados sensíveis e garantir a integridade dos dados.
> 
> Ponto para o Code Practices Advisor: é fundamental seguir as melhores práticas de codificação para evitar erros de segurança e melhorar a qualidade do código.
> 
> ### 4. Conformidade (LGPD)
> 
> O sistema não está em conformidade com a Lei Geral de Proteção de Dados (LGPD), pois armazena dados sensíveis como CPF, cartões de crédito e senhas sem o devido tratamento e proteção.
> 
> ### 5. Perguntas em aberto
> 
> - Como podemos garantir que os dados sensíveis sejam armazenados e tratados corretamente?
> - Quais são as medidas de segurança necessárias para proteger os dados dos usuários?
> - Como podemos melhorar a integridade dos dados e evitar erros de segurança?
