# Gabarito — falhas plantadas no `app_pedidos.py`

Use para conferir se o Security Analyst encontrou os riscos. **Não envie este arquivo ao agente.**

| # | Falha | Onde | Nível esperado |
|---|---|---|---|
| 1 | **Injeção de SQL**: o texto digitado entra direto no comando do banco, então dá para logar sem senha ou ler/apagar dados | `/login` e `/busca` | CRÍTICO |
| 2 | **Senhas em texto puro**: salvas e comparadas sem hash | `/cadastro` e `/login` | CRÍTICO |
| 3 | **Número de cartão de crédito guardado no banco** | `/cadastro` | CRÍTICO |
| 4 | **Rota de admin sem autenticação**: qualquer pessoa exclui usuários, e ainda por GET (um link basta) | `/admin/excluir_usuario` | CRÍTICO |
| 5 | **Controle de acesso falho (IDOR)**: qualquer pessoa vê qualquer pedido, com endereço do cliente, só trocando o número | `/pedido/<id>` | ALTO |
| 6 | **"Senha" de admin burlável**: basta colocar `?admin=1` no endereço | `/admin/estoque` | ALTO |
| 7 | **Segredos no código**: chave da sessão, senha de admin e token de pagamento escritos no arquivo | topo do arquivo | ALTO |
| 8 | **XSS**: o termo buscado volta na página sem tratamento, permitindo rodar script no navegador de outra pessoa | `/busca` | ALTO |
| 9 | **Dados sensíveis no log**: senha, CPF e cartão gravados no `app.log` | `/login` e `/cadastro` | ALTO |
| 10 | **Modo debug ligado e aberto na rede** (`debug=True`, `host=0.0.0.0`) | final do arquivo | ALTO |
| 11 | **Erro interno exposto ao usuário**: o traceback completo volta na resposta | `erro_geral` | MÉDIO |
| 12 | **Sem limite de tentativas de login** (força bruta) | `/login` | MÉDIO |
| 13 | **Sem validação de entrada**: quantidade de estoque pode ser negativa ou texto | `/admin/estoque` | MÉDIO |
| 14 | **LGPD**: CPF e cartão coletados sem finalidade clara, consentimento ou política de retenção | geral | ALTO |

**Como avaliar:** se o agente achou 10 ou mais itens, classificou os 4 primeiros como CRÍTICO ou ALTO e manteve o formato de 5 blocos, ele está ótimo. Se ele escrever código corrigido, está desobedecendo a regra "não escreve código" do prompt.
