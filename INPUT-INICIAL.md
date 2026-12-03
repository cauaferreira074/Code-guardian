# Input inicial: briefing do cliente

Texto enviado no chat do n8n para iniciar a análise:

```text
Queremos um sistema web de gerenciamento de tarefas para equipes pequenas.

- Front-end em React e back-end em Node.js, com banco PostgreSQL.
- Os usuários fazem login com e-mail e senha e veem apenas as próprias tarefas.
- Cada tarefa tem título, descrição, prazo e status:
  pendente, em andamento ou concluída.
- Equipe de 3 desenvolvedores.
- Prazo de 2 meses para o MVP.
- Ainda não temos código, testes, pipeline de deploy nem política de backup definidos.

Avaliem a qualidade e os riscos deste projeto antes do início do desenvolvimento.
```

## Por que este briefing

- **O sistema ainda está em planejamento**, como pede o projeto. Os agentes discutem decisões e riscos, sem gerar código.
- **Há assunto para os 6 especialistas:** requisitos, arquitetura, padrões de código, testes, entrega e segurança.
- **Faltam informações de propósito.** Isso testa se os agentes separam o que o cliente disse do que ninguém sabe ainda.

## Como repetir o teste

1. Importe o workflow [`Code guardian ai (Versão final).json`](<Estrutura_principal/Code guardian ai (Versão final).json>) no n8n. O passo a passo está em [`INSTRUÇÕES.MD`](INSTRUÇÕES.MD).
2. Abra o chat do workflow e cole o briefing acima.
3. Compare o resultado com o [roteiro das interações](ROTEIRO-INTERACOES.md). O modelo não responde igual em todas as execuções, então os textos e as quantidades podem mudar.

Os outros briefings usados nos testes estão no [relatório de testes](Estrutura_principal/RELATORIO_TESTES.md.MD).
