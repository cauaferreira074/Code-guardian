# Exemplo de interação (teste do agente)

> Briefing **provisório**, usado só para validar o comportamento do agente antes da equipe fechar o input oficial. Depois, troque pelo briefing real e cole aqui a resposta obtida no n8n como evidência de funcionamento.

## Mensagem do Quality Orchestrator AI

> **Etapa 5 de 7 — Análise de segurança.**
> Cliente: rede de clínicas veterinárias. Sistema web de agendamento de consultas, com app para tutores e painel para atendentes. O sistema guarda nome, CPF, telefone e endereço dos tutores, histórico de atendimento dos animais e pagamento online. Time: 4 desenvolvedores (2 juniores), prazo de 4 meses para o MVP. O Architecture Inspector sugeriu arquitetura em camadas com API única para app e painel.
> Security Analyst, quais são os principais riscos e controles?

## Resposta esperada do Security Analyst

### 1. Leitura do contexto
O sistema trata dados pessoais (incluindo CPF) e pagamentos, o que o torna alvo de vazamento de dados e fraude. Os atacantes mais prováveis são automatizados (robôs testando senhas e falhas conhecidas), além de usuários tentando acessar dados de outros tutores. Recomendo exigência de segurança **alta** para dados pessoais e pagamento, e **moderada** para o restante. Todo dado é sensível até que se prove o contrário.

### 2. Riscos e controles

- **SEC-01 Acesso a dados de outro tutor (controle de acesso falho)**, nível CRÍTICO
  - Ameaça: um tutor altera o número do agendamento na requisição e vê dados de outra pessoa.
  - Probabilidade / Impacto: Alta / Alto.
  - Controle recomendado: a API deve conferir, em toda requisição, se o recurso pertence ao usuário logado. Perfis separados para tutor, atendente e administrador, seguindo o menor privilégio.
  - Como verificar: 100% das rotas com teste de permissão e nenhum acesso cruzado nos testes.

- **SEC-02 Pagamento e dados de cartão**, nível CRÍTICO
  - Ameaça: vazamento de dados de cartão e fraude.
  - Probabilidade / Impacto: Média / Alto.
  - Controle recomendado: não armazenar dados de cartão. Usar um intermediador de pagamento certificado, com o cliente pagando no ambiente do intermediador.
  - Como verificar: nenhum campo de cartão no banco de dados.

- **SEC-03 Senhas fracas e ataque de força bruta**, nível ALTO
  - Ameaça: robôs testam milhares de senhas até acertar.
  - Probabilidade / Impacto: Alta / Médio.
  - Controle recomendado: senhas guardadas com hash forte (nunca em texto puro), limite de tentativas com bloqueio temporário e MFA obrigatório para atendentes e administradores.
  - Como verificar: senhas com hash no banco e bloqueio ativado após 5 tentativas.

- **SEC-04 Injeção (SQL e outras)**, nível ALTO
  - Ameaça: o atacante envia comandos disfarçados em campos de formulário para ler ou apagar o banco. Injeção de SQL é quando um texto digitado vira comando no banco de dados.
  - Probabilidade / Impacto: Média / Alto.
  - Controle recomendado: validar toda entrada no servidor e usar consultas parametrizadas, nunca montando comandos com texto do usuário.
  - Como verificar: 0 achados de injeção na análise automática e no teste de segurança.

- **SEC-05 Segredos expostos no código**, nível ALTO
  - Ameaça: chaves da API de pagamento ou senha do banco publicadas no GitHub.
  - Probabilidade / Impacto: Média / Alto.
  - Controle recomendado: segredos só em variáveis de ambiente ou cofre de segredos, com troca imediata se algum vazar.
  - Como verificar: 0 segredos detectados no repositório e no histórico.

- **SEC-06 Bibliotecas vulneráveis**, nível MÉDIO
  - Ameaça: uma dependência desatualizada com falha conhecida.
  - Probabilidade / Impacto: Média / Médio.
  - Controle recomendado: análise automática de dependências e atualização mensal.
  - Como verificar: 0 vulnerabilidades críticas abertas nas dependências.

- **SEC-07 Falta de rastreabilidade e de backup**, nível MÉDIO
  - Ameaça: um incidente acontece e ninguém sabe quem fez o quê, ou os dados se perdem.
  - Probabilidade / Impacto: Baixa / Alto.
  - Controle recomendado: log de ações sensíveis (login, alteração e exclusão de dados), sem gravar senhas ou CPF completo no log. Backup diário com teste de restauração.
  - Como verificar: trilha de auditoria ativa e 1 teste de restauração por trimestre.

### 3. Pontos para outros agentes
- Ponto para o **Requirements Reviewer**: incluir requisitos de LGPD (consentimento, exclusão de conta a pedido do titular).
- Ponto para o **Test Strategist**: testes de permissão por perfil (SEC-01) e um teste de segurança antes do lançamento.
- Ponto para o **DevOps Engineer**: análise automática de código, de dependências e de segredos no pipeline, bloqueando o merge em achado crítico.
- Ponto para o **Code Practices Advisor**: incluir "validar entradas" e "não expor mensagens de erro internas" no checklist de code review.

### 4. Conformidade (LGPD)
O sistema trata dados pessoais dos tutores (nome, CPF, contato, endereço). Precisa de base legal clara para cada dado, coleta só do necessário, política de privacidade, canal para o titular pedir acesso ou exclusão e um plano para comunicar vazamentos.

### 5. Perguntas em aberto
- O CPF é realmente necessário ou só o telefone basta? Menos dado coletado significa menos risco.
- Qual intermediador de pagamento o cliente pretende usar?
- Por quanto tempo o histórico de atendimento precisa ser guardado?


---

## Resposta obtida no n8n (evidência)

Teste executado em **30/11/2026** no workflow [`workflow-security-analyst.json`](workflow-security-analyst.json), com o modelo local **`llama-3.2-3b-instruct`** (LM Studio), temperatura 0.3. Como rodar: [`COMO-RODAR.md`](COMO-RODAR.md).

### Teste 1: análise de segurança (execução #7, 2min23s, 2.448 tokens)

**Mensagem enviada:**

> Análise de segurança.
> Cliente: rede de clínicas veterinárias. Sistema web de agendamento de consultas, com app para tutores e painel para atendentes. O sistema guarda nome, CPF, telefone e endereço dos tutores, histórico de atendimento dos animais e pagamento online. Time: 4 desenvolvedores (2 juniores), prazo de 4 meses para o MVP. O Architecture Inspector sugeriu arquitetura em camadas com API única para app e painel.
> Security Analyst, quais são os principais riscos e controles?

**Resposta do agente (texto original, sem edição):**

**Análise de Segurança do Sistema Web de Agendamento de Consultas**

**Leitura do Contexto**
O sistema web de agendamento de consultas é uma rede de clínicas veterinárias que requer a segurança de dados pessoais dos tutores e animais, além de proteger o pagamento online. O sistema também deve ser acessível para os atendentes e os tutores através do painel e do app.

**Riscos e Controles**

1. **Injeção SQL (SEC-01)**
   * Ameaça: Atacante pode explorar vulnerabilidades no banco de dados para obter acesso não autorizado.
   * Probabilidade / Impacto: Média / Alto
   * Controle recomendado: Implementar um sistema de validação e sanitização de entrada de dados, como o Prepared Statement em SQL.
   * Como verificar: Realizar testes de injeção SQL regularmente e garantir que os desenvolvedores estejam cientes das melhores práticas de segurança.
2. **Exposição de Dados Pessoais (SEC-02)**
   * Ameaça: Atacante pode acessar dados pessoais dos tutores e animais, como CPF e endereço.
   * Probabilidade / Impacto: Alta / Muito Alto
   * Controle recomendado: Implementar criptografia de dados em trânsito e em repouso, como SSL/TLS para proteger os dados ao serem enviados ou recebidos.
   * Como verificar: Garantir que os dados sejam armazenados em um local seguro e que as credenciais de login sejam criptografadas.
3. **Controle de Acesso Falho (SEC-03)**
   * Ameaça: Atacante pode explorar vulnerabilidades no sistema de controle de acesso para obter acesso não autorizado.
   * Probabilidade / Impacto: Média / Alto
   * Controle recomendado: Implementar um sistema de autenticação e autorização robusto, como OAuth ou JWT, para proteger os dados dos tutores e animais.
   * Como verificar: Realizar testes de acesso regularmente e garantir que os desenvolvedores estejam cientes das melhores práticas de segurança.
4. **Pagamento Online (SEC-04)**
   * Ameaça: Atacante pode explorar vulnerabilidades no sistema de pagamento online para obter acesso não autorizado ou realizar transações fraudulentas.
   * Probabilidade / Impacto: Alta / Muito Alto
   * Controle recomendado: Implementar um sistema de pagamento seguro, como PCI-DSS, para proteger os dados dos pagamentos.
   * Como verificar: Garantir que o sistema de pagamento esteja atualizado e que as credenciais de login sejam criptografadas.

**Conformidade (LGPD)**
O sistema deve garantir a conformidade com a Lei Geral de Proteção de Dados (LGPD), que exige a proteção de dados pessoais dos tutores e animais. Isso inclui:

* Armazenamento seguro de dados
* Autenticação e autorização robustas
* Criptografia de dados em trânsito e em repouso

**Perguntas em Aberto**
* Garantir que o sistema esteja atualizado com as últimas vulnerabilidades e patches.
* Realizar testes de segurança regularmente para garantir a proteção dos dados.

**Pontos para Outros Agentes**
* Ponto para o Architecture Inspector: Implementar um sistema de API única para app e painel, como sugerido.
* Ponto para o Time de Desenvolvimento: Garantir que os desenvolvedores estejam cientes das melhores práticas de segurança e implementem as controles recomendados.

![PRINT 4 - Resposta da análise de segurança no n8n](evidencias/04-resposta-agente.png)

### Teste 2: memória da conversa (execução #8, 21s, 2.521 tokens)

**Mensagem enviada:**

> Resuma em uma linha o risco SEC-01 que você citou.

**Resposta do agente:**

> O risco SEC-01 é a exposição de vulnerabilidades SQL, onde um atacante pode explorar falhas no sistema de banco de dados para obter acesso não autorizado aos dados dos tutores e animais.

O agente lembrou corretamente que o SEC-01 da resposta anterior era a injeção SQL, então o Simple Memory funcionou.

![PRINT 5 - Teste de memória](evidencias/05-teste-memoria.png)

### Comparação com a resposta esperada

| Critério do PROMPT.md | Resultado no n8n |
|---|---|
| Responde em português, sem código | ✅ Atendido |
| 5 blocos do formato | ⚠️ Os 5 aparecem, mas fora de ordem ("Pontos para outros agentes" veio por último) e sem numeração |
| Riscos com ID `SEC-xx`, ameaça, probabilidade/impacto, controle e verificação | ✅ Atendido (SEC-01 a SEC-04) |
| NÍVEL final (CRÍTICO/ALTO/MÉDIO/BAIXO) em cada risco | ❌ Ausente |
| Escala baixa/média/alta e ordem do nível mais alto para o mais baixo | ❌ Usou "Muito Alto" e começou por um risco Média/Alto |
| Perguntas em aberto | ❌ Vieram recomendações, não perguntas |
| Pontos para os agentes da equipe | ⚠️ Citou "Time de Desenvolvimento", que não é agente, e deixou de fora Test Strategist, DevOps Engineer e Requirements Reviewer |
| Memória da conversa | ✅ Atendido |

**Leitura:** a integração (n8n + LM Studio + memória) funciona de ponta a ponta, e o agente assume a persona e o escopo de segurança. As falhas de formato e algumas imprecisões técnicas da resposta são limitações do modelo pequeno (3B parâmetros), não do prompt. Exemplos: PCI-DSS citado como "sistema de pagamento" em vez de norma; SSL/TLS citado como proteção em repouso; e ficaram de fora força bruta, segredos, dependências e backup. A resposta esperada acima mostra o comportamento-alvo. Um modelo maior, como o `qwen2.5-7b-instruct` ou o `llama-3.1-8b-instruct`, tende a seguir melhor as regras de formato.
