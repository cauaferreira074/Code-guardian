# Roteiro das interações

Como o Quality Orchestrator conduziu a equipe, do briefing ao relatório final. Os trechos entre aspas foram copiados do [log da execução](evidencias/log-execucao.md).

```mermaid
flowchart TD
    C[Cliente envia o briefing] --> O[Quality Orchestrator cria o plano]
    O --> R[Requirements Reviewer]
    O --> A[Architecture Inspector]
    O --> P[Code Practices Advisor]
    O --> T[Test Strategist]
    O --> D[DevOps Engineer]
    O --> S[Security Analyst]
    R --> M[Aguardar especialistas]
    A --> M
    P --> M
    T --> M
    D --> M
    S --> M
    M --> I[Calcular indicadores]
    I --> F[Metrics & Reporting Agent escreve o relatório]
    F --> Z[Relatório no chat e em arquivo]
```

## Cena 1: o cliente apresenta o projeto

O cliente pede a avaliação de um sistema web de gerenciamento de tarefas para equipes pequenas, antes de começar a programar. O texto completo está em [`INPUT-INICIAL.md`](INPUT-INICIAL.md).

## Cena 2: o orquestrador cria o plano

**Rafael Martins (Quality Orchestrator)** organiza os fatos, aponta o que falta e dá uma missão a cada especialista. Ele não analisa riscos. Como o cliente não deu nome ao sistema, ele escreve "Nome não informado" em vez de inventar um.

| Para quem | Missão dada pelo orquestrador |
|---|---|
| Requirements Reviewer | "Verificar se os requisitos funcionais e não funcionais estão claros e bem definidos." |
| Architecture Inspector | "Avaliar a arquitetura do sistema e garantir que ela seja escalável e segura." |
| Code Practices Advisor | "Verificar se as práticas de código são adequadas para o projeto e se há necessidade de implementar padrões ou frameworks específicos." |
| Test Strategist | "Definir uma estratégia de testes para garantir a qualidade do sistema, incluindo testes unitários, integração e de aceitação." |
| DevOps Engineer | "Avaliar a infraestrutura de produção e implementar um pipeline de deploy eficiente." |
| Security Analyst | "Verificar se o sistema está seguro e protegido contra ameaças comuns." |

Ele encerra passando a palavra: "Agora é hora de cada especialista atuar dentro de seu escopo e fornecer suas análises e recomendações para o projeto."

## Cena 3: os especialistas respondem

Cada um recebe o briefing e o plano, e responde com 4 ocorrências da própria área. Eles não veem as respostas uns dos outros.

| Especialista | O que levantou | Principal recomendação |
|---|---|---|
| **Beatriz Almeida** (Requirements Reviewer) | Visibilidade das tarefas na equipe, regras de prazo e status, critérios de aceitação, requisitos não funcionais | REQ-03: "Definir critérios claros de aceitação do MVP." |
| **Helena Martins** (Architecture Inspector) | Desenho da API, modelo de dados, complexidade para o tamanho da equipe, regra de acesso às tarefas | ARC-02: "Recomenda-se que seja definido um modelo de dados claro e consistente para o sistema." |
| **Lucas Ferreira** (Code Practices Advisor) | Convenções de código, tratamento de erros, revisão de código, injeção de dependências | COD-01: "Estabelecer e seguir uma política de convenções de código para garantir consistência e legibilidade do código." |
| **Mariana Costa** (Test Strategist) | Testes de login, isolamento de tarefas entre usuários, testes de status e prazos, automação | TST-04: "Implementar uma ferramenta de automação de testes para garantir a qualidade do sistema." |
| **André Oliveira** (DevOps Engineer) | Pipeline de CI/CD, guarda de segredos, backup do PostgreSQL, monitoramento e logs | DEV-03: "Implementar um plano de backup e restauração para o PostgreSQL, incluindo a criação de cópias de segurança regularmente." |
| **Rafael Duarte** (Security Analyst) | Hash de senhas, injeção de SQL, XSS, política de privacidade (LGPD) | SEC-01: "Implementar hashes seguros, como bcrypt ou Argon2, para armazenar senhas." |

## Cena 4: o sistema junta e conta

O workflow espera os 6 especialistas terminarem. Depois, um nó de código, sem IA, lê as respostas e calcula os indicadores:

- **24 ocorrências:** 4 CRÍTICAS, 15 ALTAS e 5 MÉDIAS.
- **Classificação:** 6 problemas confirmados, 10 itens não verificados e 8 riscos potenciais.
- **Os 6 especialistas** responderam no formato correto.

## Cena 5: o relatório final

**Eduardo Mendes (Metrics & Reporting Agent)** recebe os números prontos e escreve o relatório. As quatro primeiras prioridades são:

1. REQ-03: critérios de aceitação do MVP.
2. TST-02: isolamento de tarefas entre usuários.
3. TST-04: automação de testes.
4. DEV-02: guarda de segredos.

O relatório termina com a **proposta de software**, dividida em requisitos do MVP, arquitetura, padrões de código, testes, entrega e segurança. O texto completo está em [`relatorio-final.md`](evidencias/relatorio-final.md).
