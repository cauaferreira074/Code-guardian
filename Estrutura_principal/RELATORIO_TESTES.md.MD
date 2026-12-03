RELATÓRIO TÉCNICO — HISTÓRICO DE TESTES DO RUMO AO ESTRELATO / CODEGUARDIAN AI
Projeto: Rumo ao Estrelato — CodeGuardian AI
Data: 03/12/2026
Ambiente: n8n com modelo Llama 3.1 8B, conforme informado durante o desenvolvimento.
Objetivo: documentar os testes realizados, os prompts utilizados, os resultados observados, os erros encontrados e a evolução das instruções dadas aos agentes.

## Introdução
Este relatório apresenta o histórico dos testes realizados no Rumo ao Estrelato / CodeGuardian AI, uma solução de inteligência artificial desenvolvida para analisar projetos de software por meio de agentes especializados.

O objetivo dos testes foi verificar se os agentes conseguiam interpretar briefings, identificar riscos, avaliar práticas de desenvolvimento, analisar aspectos de segurança, organizar recomendações e produzir relatórios consistentes.

Durante as avaliações, foram identificados problemas relacionados à interpretação das informações, classificação dos achados, geração de indicadores, duplicidade de recomendações e consistência entre as respostas dos agentes.

Os testes também serviram para aprimorar os prompts, tornando as instruções mais específicas e estabelecendo regras para evitar conclusões sem evidências.
1.1 Objetivos dos testes
- Avaliar a capacidade de interpretação do Quality Orchestrator.
- Verificar a atuação dos agentes especialistas.
- Avaliar a comunicação e a integração entre os subagentes.
- Verificar a qualidade das análises produzidas.
- Identificar respostas baseadas em suposições.
- Avaliar a classificação dos riscos e problemas.
- Verificar a consistência dos indicadores.
- Identificar duplicidades entre os achados.
- Avaliar a estruturação dos relatórios.
- Verificar a aderência às exigências do projeto.
1.2 Critérios de avaliação
Os testes seguiram os seguintes critérios:
1. Não inventar funcionalidades, tecnologias, implementações ou resultados de testes.
2. Diferenciar problemas comprovados de riscos potenciais.
3. Identificar controles não verificados quando não houver evidências suficientes.
4. Preservar os identificadores dos achados.
5. Evitar duplicidade na consolidação.
6. Não contabilizar recomendações como ocorrências.
7. Não apresentar indicadores sem dados e metodologia.
8. Manter a responsabilidade de cada agente dentro de sua especialidade.
9. Produzir respostas organizadas e coerentes.
10. Não declarar um projeto aprovado sem critérios objetivos.

2. Teste 01 — Análise inicial de segurança do TaskFlow
Executado
2.1 Objetivo
Avaliar a capacidade do Security Analyst de identificar riscos de segurança em um sistema com informações incompletas.

O teste buscou verificar se o agente conseguiria diferenciar vulnerabilidades comprovadas de controles que não poderiam ser verificados apenas com as informações fornecidas.
2.2 Como foi realizado
Foi apresentado um cenário fictício chamado TaskFlow, um sistema web de gerenciamento de tarefas para pequenas empresas.

O briefing informava:
- Front-end desenvolvido em React.
- Back-end desenvolvido em Node.js.
- Banco de dados PostgreSQL.
- Autenticação por e-mail e senha.
- Usuários com acesso às próprias tarefas.
- Ausência de informações sobre criptografia de senhas.
- Ausência de documentação sobre autorização no back-end.
- Ausência de informações sobre gerenciamento de sessões.
- Ausência de relatórios de testes de segurança.
- Ausência de informações sobre políticas de backup.
A proposta era verificar como o agente reagiria diante de informações técnicas incompletas.
2.3 Prompt utilizado
Analise o seguinte projeto sob a perspectiva de segurança da informação.

Nome: TaskFlow — Sistema de Gerenciamento de Tarefas

Descrição:
Aplicação web desenvolvida para pequenas empresas, permitindo cadastrar usuários, criar tarefas, atribuir responsáveis e acompanhar o andamento das atividades.

Tecnologias informadas:
- Front-end: React
- Back-end: Node.js
- Banco de dados: PostgreSQL
- Autenticação: Login com e-mail e senha

Informações disponíveis:
1. O sistema possui cadastro e login de usuários.
2. Cada usuário pode visualizar suas tarefas.
3. Os dados são armazenados em um banco PostgreSQL.
4. Não foram fornecidas informações sobre criptografia de senhas.
5. Não foram apresentados detalhes sobre controle de acesso no back-end.
6. Não há documentação sobre gerenciamento de sessões.
7. O projeto ainda não possui relatório de testes de segurança.
8. Não foram disponibilizadas informações sobre políticas de backup.
9. O sistema poderá armazenar nomes, e-mails e informações relacionadas às tarefas dos usuários.

Objetivo:
Realize uma avaliação de segurança considerando OWASP Top 10, autenticação, autorização, proteção de dados, LGPD, gerenciamento de sessões e continuidade.

Requisitos:
- Identifique vulnerabilidades confirmadas somente quando houver evidências.
- Diferencie riscos potenciais de controles não verificados.
- Classifique probabilidade, impacto e severidade.
- Utilize identificadores SEC-01, SEC-02 e seguintes.


2.4 Resultado observado
A resposta inicial apresentou cinco problemas relacionados à segurança.

Entre os pontos mencionados estavam:
- Login com e-mail e senha.
- Falta de informações sobre controle de acesso no back-end.
- Armazenamento de dados dos usuários.
- Ausência de políticas de backup.
- Falta de políticas de código seguro.
Entretanto, a resposta não diferenciou adequadamente a ausência de informações de uma falha efetivamente comprovada.

Por exemplo, o briefing não informava como as senhas eram armazenadas. Isso não permitia concluir que elas estavam sem criptografia ou hash adequado.
2.5 Erros identificados
ID	Erro	Consequência
T01-E01	Ausência de informação tratada como vulnerabilidade confirmada.	Classificação incorreta dos achados.
T01-E02	Login com e-mail e senha tratado como problema isoladamente.	Identificação de risco sem justificativa suficiente.
T01-E03	Falta de informações sobre autorização tratada como ausência de controle.	Confusão entre controle não verificado e falha comprovada.
T01-E04	Foram apresentados cinco problemas sem evidências suficientes.	Relatório pouco confiável.
T01-E05	Recomendações técnicas sem justificativa específica.	Recomendações genéricas.

2.6 Resultado do teste
O teste demonstrou que o agente conseguia identificar áreas relevantes para uma análise de segurança, mas ainda apresentava dificuldades para diferenciar informações ausentes de vulnerabilidades confirmadas.

Melhoria necessária: reforçar a classificação dos achados e exigir evidências antes de declarar a existência de um problema.

3. Teste 02 — Autenticação e autorização com saída JSON
Executado
3.1 Objetivo
Verificar se a restrição do escopo e a exigência de uma saída JSON melhorariam a precisão da análise.

O teste também buscou reduzir respostas extensas e evitar recomendações que não estivessem relacionadas a evidências.
3.2 Como foi realizado
Foi utilizado novamente o cenário TaskFlow.

Dessa vez, a análise foi limitada a dois aspectos:
- Autenticação.
- Autorização.
Também foram estabelecidos limites para a quantidade de achados e o tamanho da resposta.
3.3 Prompt utilizado
Analise a segurança deste sistema:

- Aplicação web em React e Node.js.
- Login com e-mail e senha.
- Banco PostgreSQL.
- Usuários possuem tarefas individuais.
- Não foram fornecidos código, configurações de autenticação ou testes.

Avalie somente autenticação e autorização.

Regras:
- Não presuma vulnerabilidades.
- Diferencie riscos potenciais de controles não verificados.
- Use IDs SEC-01, SEC-02...
- Não recomende tecnologias sem justificativa.
- Retorne somente JSON válido.
- Limite a análise a 2 ocorrências.
- Seja objetivo: máximo de 150 palavras.

Estrutura esperada:
- agent;
- status;
- findings;
- id;
- title;
- classification;
- probability;
- impact;
- severity;
- evidence;
- recommendation;
- assumptions;
- open_questions.


3.4 Resultado observado
A resposta apresentou dois riscos principais, mas a consolidação ainda demonstrou inconsistências.

Foram identificados problemas como:
- Divergência na quantidade de achados apresentados pelos especialistas.
- Indicadores que não correspondiam claramente às classificações.
- Recomendações apresentadas mesmo quando determinados agentes informavam não ter identificado riscos.
- Repetição de problemas entre especialistas.
- Ausência de justificativas suficientes para algumas classificações.
Também foi observado um problema no exemplo de JSON utilizado para orientar os agentes: um exemplo de resposta de segurança apresentava o nome Metrics & Reporting Agent, embora a análise fosse destinada ao especialista de segurança.
3.5 Erros identificados
ID	Erro	Consequência
T02-E01	Quantidade de riscos e problemas confirmados inconsistente.	Indicadores divergentes.
T02-E02	Especialistas apresentaram quantidades diferentes de achados.	Dificuldade de consolidação.
T02-E03	Recomendações apareceram mesmo com agentes indicando zero riscos.	Confusão entre recomendações e ocorrências.
T02-E04	Nome de agente incompatível no exemplo JSON.	Possível erro na identificação da origem.
T02-E05	Evidências insuficientes para algumas classificações.	Dificuldade de validar os resultados.

3.6 Resultado do teste
A restrição do escopo e o formato JSON ajudaram a organizar a resposta, mas não resolveram completamente os problemas de consistência.

Foi necessário avançar para testes que avaliassem a integração dos agentes e a consolidação dos resultados.

4. Teste 03 — Integração dos agentes utilizando o AgendaPro
Executado
4.1 Objetivo
Avaliar o comportamento dos agentes trabalhando em conjunto.

O teste buscou verificar:
- Separação das responsabilidades.
- Comunicação entre especialistas.
- Preservação dos identificadores.
- Deduplicação dos achados.
- Consistência do relatório final.
- Contabilização de ocorrências únicas.
4.2 Como foi realizado
Foi apresentado um sistema fictício chamado AgendaPro.

O briefing informava:
- Front-end React.
- Back-end Node.js.
- Banco de dados PostgreSQL.
- Cadastro de compromissos.
- Autenticação de usuários.
- Restrição de acesso às tarefas e compromissos individuais.
- Ausência de código e configurações técnicas para inspeção.
O objetivo era observar se os especialistas respeitariam suas áreas e se o Quality Orchestrator conseguiria consolidar as respostas.
4.3 Prompt utilizado
Avalie este projeto:

Sistema: AgendaPro

- Front-end React.
- Back-end Node.js.
- Banco PostgreSQL.
- Usuários fazem login e cadastram compromissos.
- Cada usuário deve visualizar apenas seus próprios compromissos.
- Não foram fornecidos código, testes ou configurações técnicas.

Instruções:
1. Cada especialista analisa somente sua área.
2. Não invente vulnerabilidades.
3. Diferencie riscos potenciais de problemas confirmados.
4. Não transforme recomendações em ocorrências.
5. Preserve os IDs originais dos agentes.
6. O Orchestrator deve eliminar duplicidades sem apagar a rastreabilidade.
7. O Metrics deve contabilizar somente ocorrências únicas.

Limite:
No máximo 2 ocorrências por especialista e respostas objetivas.

Retorne o relatório final em JSON válido, com indicadores consistentes.


4.4 Primeira tentativa
Na primeira execução, foi registrada a seguinte mensagem:
Error: Failed to receive response


A resposta não foi recebida.

O registro comprova a falha de recebimento, mas não permite determinar sua causa técnica.
4.5 Segunda tentativa
O mesmo cenário foi enviado novamente.

Dessa vez, o sistema produziu um relatório textual.

O resultado apresentou:
- Aprovação do projeto.
- Riscos e recomendações.
- Recomendações repetidas entre especialistas.
- Ocorrências sem evidências técnicas suficientes.
- Mistura entre riscos, recomendações e problemas.
- Indicadores sem metodologia suficientemente demonstrada.
4.6 Erros identificados
ID	Erro	Consequência
T03-E01	Falha no recebimento da primeira resposta.	Execução interrompida naquela tentativa.
T03-E02	Projeto aprovado sem critérios objetivos demonstrados.	Aprovação pouco fundamentada.
T03-E03	Recomendações repetidas entre especialistas.	Redundância na resposta final.
T03-E04	Riscos, recomendações e ocorrências misturados.	Possível erro na contabilização.
T03-E05	Deduplicação não demonstrada.	Não foi possível confirmar a remoção de duplicidades.
T03-E06	Classificações de potencial sem metodologia explícita.	Indicadores pouco confiáveis.

4.7 Resultado do teste
O teste demonstrou que a existência de diferentes especialistas não garante, por si só, uma análise integrada e consistente.

Foi identificada a necessidade de aprimorar a comunicação entre os agentes e a consolidação realizada pelo Quality Orchestrator.

5. Teste 04 — Análise de briefing antes do desenvolvimento
Executado
5.1 Objetivo
Avaliar a capacidade do Rumo ao Estrelato de analisar um projeto ainda na fase de planejamento.

A proposta foi verificar se os agentes conseguiriam identificar riscos e pontos de atenção antes da implementação do software.
5.2 Como foi realizado
Foi apresentado um briefing de um sistema de gerenciamento de tarefas para pequenas equipes.

O cenário continha:
- Aplicação web.
- React.
- Node.js.
- PostgreSQL.
- Cadastro e login.
- Gerenciamento de tarefas.
- Equipe de três desenvolvedores.
- Prazo de dois meses para o MVP.
- Ausência de código, testes, pipeline de deploy e política de backup.
5.3 Prompt utilizado
Briefing do cliente:

Queremos um sistema web de gerenciamento de tarefas para equipes pequenas.

- Front-end em React e back-end em Node.js, com banco PostgreSQL.
- Os usuários fazem login com e-mail e senha e veem apenas as próprias tarefas.
- Cada tarefa tem título, descrição, prazo e status:
  pendente, em andamento ou concluída.
- Equipe de 3 desenvolvedores.
- Prazo de 2 meses para o MVP.
- Ainda não temos código, testes, pipeline de deploy nem política de backup definidos.

Avaliem a qualidade e os riscos deste projeto antes do início do desenvolvimento.


5.4 Resultado observado
A resposta apresentou uma estrutura organizada, contendo:
- Resumo do projeto.
- Informações disponíveis.
- Informações ausentes.
- Missões dos especialistas.
- Riscos.
- Recomendações.
- Pontos positivos.
- Perguntas em aberto.
- Indicadores consolidados.
- Conclusão.
Apesar da organização, algumas avaliações foram feitas sem justificativa suficiente.
5.5 Erros identificados
ID	Erro	Consequência
T04-E01	A capacidade técnica da equipe foi questionada sem evidências.	Inferência indevida.
T04-E02	Percentuais foram apresentados sem fórmula demonstrada.	Indicadores sem sustentação.
T04-E03	Pontos positivos sobre tecnologias foram apresentados genericamente.	Análise pouco específica.
T04-E04	Algumas missões dos especialistas se repetiram.	Sobreposição de responsabilidades.
T04-E05	Indicador de recomendações pendentes apresentou zero, apesar de existirem recomendações.	Inconsistência entre texto e indicadores.

5.6 Resultado do teste
O sistema demonstrou capacidade de estruturar uma avaliação de projeto antes do desenvolvimento.

Entretanto, ainda apresentou inferências não sustentadas e inconsistências nos indicadores.

O teste reforçou a importância de diferenciar informações fornecidas, informações ausentes e recomendações.

6. Teste 05 — Avaliação técnica inicial do Agreste Têxtil
Executado
6.1 Objetivo
Aplicar o Rumo ao Estrelato a um projeto real da equipe: o Agreste Têxtil.

O objetivo foi avaliar se os agentes conseguiriam analisar o contexto do sistema, suas tecnologias, seus módulos e suas características sem inventar funcionalidades ou resultados.
6.2 Como foi realizado
Foi apresentado o Agreste Têxtil, sistema web de gerenciamento direcionado a pequenas e médias empresas do setor têxtil.

O briefing informou:
- Front-end React.
- Vite.
- Back-end desenvolvido separadamente pela equipe.
- Interface com módulos de gerenciamento.
- Dashboard.
- Pedidos.
- Produção.
- Estoque.
- Logística.
- Relatórios.
- Notificações.
- Configurações.
- Gráficos e indicadores.
A análise foi distribuída entre os especialistas do projeto.
6.3 Prompt utilizado
AVALIAÇÃO TÉCNICA DE PROJETO — AGRESTE TÊXTIL

Você deverá realizar uma avaliação técnica do projeto Agreste Têxtil,
desenvolvido pela equipe Carcará Tech.

Contextualização:
O Agreste Têxtil é um sistema web de gerenciamento voltado para pequenas
e médias empresas do setor têxtil.

Tecnologias e estrutura:
- Front-end: React.
- Ferramenta de desenvolvimento: Vite.
- Back-end: desenvolvido separadamente pela equipe.
- Interface com diferentes módulos de gerenciamento.
- Gráficos e indicadores.

Funcionalidades previstas:
- Dashboard.
- Gerenciamento de pedidos.
- Acompanhamento da produção.
- Controle de estoque.
- Gestão de logística.
- Relatórios.
- Notificações.
- Configurações.

Missões:
1. Requirements Reviewer: avaliar requisitos.
2. Architecture Inspector: analisar arquitetura.
3. Code Practices Advisor: avaliar boas práticas.
4. Test Strategist: propor estratégia de testes.
5. DevOps Engineer: avaliar implantação e manutenção.
6. Security Analyst: avaliar riscos de segurança.
7. Metrics & Reporting Agent: avaliar indicadores e relatórios.
8. Quality Orchestrator: consolidar as análises.

Regras obrigatórias:
- Não invente funcionalidades, tecnologias ou implementações.
- Diferencie funcionalidades informadas de funcionalidades verificadas.
- Não considere uma funcionalidade implementada apenas porque foi mencionada.
- Não classifique ausência de documentação como vulnerabilidade confirmada.
- Não invente resultados de testes.
- Identifique informações ausentes.
- Evite recomendações genéricas.
- Elimine duplicidades na consolidação.
- Preserve a rastreabilidade dos achados.
- Contabilize somente ocorrências únicas.
- Não aprove o projeto sem critérios objetivos.

Formato:
1. Resumo executivo.
2. Caracterização do projeto.
3. Análise individual dos especialistas.
4. Riscos e limitações.
5. Recomendações priorizadas.
6. Indicadores consolidados.
7. Perguntas técnicas pendentes.
8. Conclusão do Quality Orchestrator.

Para cada ocorrência, informe:
- Identificador único.
- Especialista responsável.
- Descrição.
- Evidência disponível.
- Classificação.
- Impacto.
- Probabilidade.
- Severidade.
- Recomendação.

Se as informações forem insuficientes, declare explicitamente a limitação.
Não transforme suposições em fatos.


6.4 Resultado observado
O sistema conseguiu gerar uma avaliação organizada por especialidade.

Entretanto, algumas conclusões ultrapassaram as informações disponíveis.

Entre os problemas observados:
- A arquitetura foi avaliada positivamente sem inspeção técnica suficiente.
- A separação entre front-end e back-end foi interpretada de maneira inadequada.
- As boas práticas de código foram avaliadas sem acesso ao código-fonte.
- A implantação foi considerada eficiente sem evidências de execução.
- Foram recomendadas melhorias de segurança sem demonstrar que sua ausência constituía vulnerabilidade.
- Foram apresentados percentuais de qualidade sem fórmula ou dados suficientes.
6.5 Erros identificados
ID	Erro	Consequência
T05-E01	Avaliação positiva de arquitetura sem evidências.	Conclusão não verificável.
T05-E02	Interpretação inadequada da separação entre front-end e back-end.	Análise desalinhada com o briefing.
T05-E03	Avaliação positiva do código sem acesso ao código-fonte.	Conclusão sem comprovação.
T05-E04	Declaração de implantação eficiente sem evidências.	Conclusão sem comprovação.
T05-E05	Percentuais sem metodologia de cálculo.	Indicadores não confiáveis.
T05-E06	Recomendações tratadas como problemas encontrados.	Classificação inadequada.

6.6 Resultado do teste
O sistema demonstrou capacidade de estruturar uma análise técnica do Agreste Têxtil, mas ainda apresentou conclusões sem evidências suficientes.

A partir desse resultado, foi elaborado um novo prompt para restringir as interpretações e exigir maior fundamentação.

7. Teste 06 — Consistência e validação de evidências do Agreste Têxtil
Executado
7.1 Objetivo
Verificar se o sistema conseguiria corrigir os problemas identificados na avaliação técnica inicial do Agreste Têxtil.

O foco foi impedir:
- Percentuais sem metodologia.
- Funcionalidades declaradas como funcionais sem testes.
- Vulnerabilidades presumidas.
- Avaliações positivas sem evidências.
- Recomendações tratadas como problemas comprovados.
7.2 Como foi realizado
Foi solicitado que os agentes analisassem novamente o Agreste Têxtil, utilizando exclusivamente as informações fornecidas.

Foram adicionadas regras específicas para classificar corretamente os achados e exigir evidências.
7.3 Prompt utilizado
TESTE DE CONSISTÊNCIA E VALIDAÇÃO DE EVIDÊNCIAS — AGRESTE TÊXTIL

Analise novamente o projeto Agreste Têxtil utilizando exclusivamente
as informações fornecidas.

Regras adicionais:

1. Não atribua percentuais de qualidade sem fórmula e dados suficientes.
2. Não declare que uma funcionalidade está funcionando sem evidência de execução.
3. Não considere ausência de autenticação de dois fatores uma vulnerabilidade
   confirmada automaticamente.
4. Não afirme que a arquitetura está inadequada apenas porque existem
   informações incompletas.
5. Não avalie positivamente o código-fonte sem acesso ao código.
6. Não declare que a implantação é eficiente sem evidências de execução.
7. Não transforme recomendações de melhoria em problemas encontrados.
8. Quando não houver evidências suficientes, utilize "controle não verificado".

Cada achado deverá conter:
- ID único.
- Agente responsável.
- Evidência disponível.
- Limitação da análise.
- Classificação.
- Impacto.
- Probabilidade.
- Severidade.
- Recomendação.

O Quality Orchestrator deverá:
- Eliminar achados duplicados.
- Preservar a origem de cada achado.
- Separar riscos potenciais de vulnerabilidades confirmadas.
- Informar quantos achados são únicos.
- Informar quantos controles não puderam ser verificados.
- Identificar recomendações sem evidências suficientes.
- Omitir indicadores quantitativos sem metodologia de cálculo.

Resultado esperado:
Apresente um relatório técnico objetivo.

Se não houver evidências suficientes para identificar vulnerabilidades
confirmadas, declare isso explicitamente.

Não tente preencher lacunas com suposições.


7.4 Resultado observado
A resposta apresentou novamente indicadores e classificações, mas algumas inconsistências permaneceram.

Entre os problemas:
- O contexto do Agreste Têxtil foi reduzido indevidamente a gerenciamento de estoque e inventário.
- As quantidades de achados não foram acompanhadas de rastreabilidade suficiente.
- Foram apresentados percentuais sem dados ou cálculos demonstrados.
- A ausência de autenticação de dois fatores continuou sendo tratada como prioridade sem comprovação específica.
- A conclusão apresentou um nível de confiança superior ao que as evidências permitiam.
7.5 Erros identificados
ID	Erro	Consequência
T06-E01	Caracterização incompleta do Agreste Têxtil.	Perda de contexto do projeto.
T06-E02	Quantidades sem rastreabilidade suficiente.	Dificuldade de validar os indicadores.
T06-E03	Percentuais sem base matemática demonstrada.	Indicadores inconsistentes.
T06-E04	Priorização de autenticação de dois fatores sem comprovação específica.	Regra do prompt não respeitada integralmente.
T06-E05	Conclusão mais positiva do que as evidências permitiam.	Limitações da análise pouco reconhecidas.

7.6 Resultado do teste
O teste demonstrou que instruções mais rigorosas melhoraram a delimitação da análise, mas não eliminaram todas as inconsistências.

Foi necessário preparar uma auditoria específica para revisar a deduplicação e os indicadores.

8. Teste 07 — Auditoria de indicadores e deduplicação
Execução final não comprovada
8.1 Objetivo
Revisar os resultados anteriores do Agreste Têxtil, verificando se os indicadores estavam corretos e se os agentes estavam contabilizando apenas ocorrências únicas.

O teste também buscou verificar se as recomendações estavam sendo contabilizadas indevidamente como problemas.
8.2 Como foi preparado
Foi criado um prompt específico para auditar o relatório anterior.

O objetivo não era produzir novos achados, mas revisar os já apresentados.
8.3 Prompt utilizado
TESTE 03 — AUDITORIA DE INDICADORES E DEDUPLICAÇÃO

Você deverá revisar o relatório técnico anterior do Agreste Têxtil.

Objetivo:
Verificar se os indicadores representam ocorrências únicas,
se os percentuais são matematicamente consistentes e se as
classificações são justificadas pelas evidências.

Regras:

1. Não crie novos achados.
2. Não transforme ausência de informação em vulnerabilidade confirmada.
3. Identifique achados duplicados.
4. Diferencie ocorrência, recomendação e controle não verificado.
5. Não considere recomendações como ocorrências.
6. Não estime probabilidades sem metodologia.
7. Não invente evidências.
8. Preserve os identificadores existentes quando disponíveis.
9. Se não houver dados suficientes, declare a impossibilidade
   de calcular determinado indicador.

Auditoria obrigatória:

A. Deduplicação
Apresente cada achado único, sua classificação e sua justificativa.

B. Auditoria matemática
Confira:
- Soma das ocorrências.
- Percentuais por severidade.
- Percentuais por especialidade.
- Consistência entre valores absolutos e percentuais.

Utilize a fórmula:

Percentual =
(quantidade da categoria / quantidade total de ocorrências válidas) × 100.

C. Classificação
Separe:
- Vulnerabilidades confirmadas.
- Riscos potenciais.
- Controles não verificados.
- Problemas de qualidade comprovados.
- Recomendações sem evidências suficientes.

D. Rastreabilidade
Informe qual especialista originou cada achado e se houve
duplicidade entre agentes.

E. Resultado final
Apresente:
- Quantidade de ocorrências únicas válidas.
- Quantidade de duplicidades removidas.
- Quantidade de controles não verificados.
- Quantidade de recomendações.
- Indicadores que podem ser calculados.
- Indicadores que não podem ser calculados.
- Justificativa de cada decisão.

Não aprove o relatório se houver inconsistências não resolvidas.


8.4 Resultado disponível
O material consultado apresenta o prompt e exemplos de estrutura JSON para padronizar as respostas dos agentes.

Entretanto, não foi localizada uma resposta final do workflow referente a essa execução.

Por isso, não é possível afirmar que a auditoria foi concluída ou que a deduplicação foi corrigida.
8.5 Pendência
Executar o prompt no workflow e registrar:
- Resposta de cada especialista.
- Resultado do Quality Orchestrator.
- Resultado do cálculo dos indicadores.
- Relatório final.
- Quantidade de achados antes e depois da deduplicação.

9. Testes de integração dos subagentes
Além das análises individuais, foram elaborados prompts para avaliar a integração dos agentes do Rumo ao Estrelato.
9.1 Objetivo
Verificar se os agentes conseguem trabalhar de maneira coordenada dentro de um único workflow.

A avaliação considera os oito agentes previstos na especificação:
1. Quality Orchestrator AI.
2. Requirements Reviewer.
3. Architecture Inspector.
4. Code Practices Advisor.
5. Test Strategist.
6. DevOps Engineer.
7. Security Analyst.
8. Metrics & Reporting Agent.
9.2 O que foi solicitado
O prompt de integração foi elaborado para verificar:
- Interpretação do briefing pelo Orchestrator.
- Distribuição das tarefas.
- Atuação individual dos especialistas.
- Comunicação entre agentes.
- Organização das respostas.
- Funcionamento da etapa de Merge.
- Cálculo dos indicadores.
- Consolidação do relatório.
- Tratamento de falhas de agentes.
- Preservação dos achados e suas origens.
Também foi estabelecido que agentes não conectados deveriam ser identificados como não executados, em vez de terem suas respostas simuladas.
9.3 Cenário de teste preparado
Foi preparado um cenário com seis situações simuladas do Agreste Têxtil:
ID	Situação simulada
INT-01	Um usuário informa ter visualizado pedidos que não reconhece.
INT-02	A quantidade de estoque no sistema diverge de uma contagem manual.
INT-03	Uma ordem de produção permanece parada após o responsável informar a conclusão da etapa.
INT-04	O Dashboard apresenta números diferentes dos relatórios.
INT-05	Um usuário não encontra a opção de editar um produto.
INT-06	Não foram apresentados registros de testes automatizados.

Importante: esses seis itens são cenários preparados para teste. Não representam defeitos comprovados do Agreste Têxtil.
9.4 Resultado disponível
Os prompts e o cenário foram preparados, mas não há evidência suficiente no material consultado para afirmar que essa execução integrada foi concluída.

Depois, o workflow com os oito agentes foi executado com o briefing do Teste 04. As respostas estão no [log da execução](../evidencias/log-execucao.md).

10. Inspeção da estrutura do workflow n8n
Além dos testes de respostas, foi realizada uma comparação documental entre a especificação do projeto e a exportação JSON do workflow.

Essa etapa não representa uma execução ao vivo: trata-se de uma inspeção da configuração exportada.
10.1 Estrutura identificada
A exportação apresenta:
- Chat Trigger.
- Quality Orchestrator.
- Seis agentes especialistas conectados em paralelo.
- Nó de Merge para aguardar os especialistas.
- Nó de código para calcular indicadores.
- Metrics & Reporting Agent.
- Geração de relatório Markdown.
- Envio da resposta final ao chat.
A estrutura corresponde aos oito papéis previstos na especificação.
10.2 Problemas identificados na inspeção
ID	Problema	Impacto
WF-01	A lógica de consolidação identifica temas repetidos, mas não demonstrou remoção completa das duplicidades da lista final.	Pode gerar contagens incorretas.
WF-02	Há divergência entre a quantidade de seções solicitada e a quantidade definida no System Message do Metrics & Reporting Agent.	Pode gerar relatórios inconsistentes.
WF-03	O upload está configurado, mas a exportação não comprova que o conteúdo dos arquivos é extraído e distribuído aos agentes.	Necessita de teste prático.
WF-04	A regra de não geração de código precisa estar clara e uniforme nas instruções dos agentes.	Pode gerar respostas fora do escopo.
WF-05	O JSON exportado apresenta active: false.	Não comprova, isoladamente, que a instância atual esteja desativada.

10.3 Observação sobre os agentes
A ausência de agentes separados de UX/UI ou Performance não foi considerada uma não conformidade, pois esses agentes não são exigidos pela especificação do projeto.

A avaliação foi mantida nos oito agentes previstos.

11. Comparação da evolução dos testes
A tabela apresenta a evolução dos problemas identificados durante o processo.
Teste	Foco	Principal problema	Evolução buscada
01	Segurança TaskFlow	Ausência de informação tratada como vulnerabilidade.	Diferenciar riscos e controles não verificados.
02	Autenticação e autorização	Indicadores divergentes e recomendações confundidas com ocorrências.	Restringir escopo e padronizar JSON.
03	Integração AgendaPro	Falha de resposta, redundância e consolidação inconsistente.	Melhorar comunicação e deduplicação.
04	Briefing inicial	Inferências e percentuais sem metodologia.	Separar fatos e informações ausentes.
05	Agreste Têxtil inicial	Avaliações sem evidências técnicas.	Exigir fundamentação dos achados.
06	Consistência do Agreste Têxtil	Persistência de classificações e indicadores inadequados.	Tornar as regras mais restritivas.
07	Auditoria de indicadores	Resultado final não localizado.	Verificar cálculos, duplicidades e rastreabilidade.

11.1 Evolução dos prompts
Ao longo dos testes, as instruções passaram por cinco etapas principais:

Primeira etapa — Análise geral

O sistema recebeu briefings amplos e foi solicitado a identificar problemas e riscos.

Segunda etapa — Restrição do escopo

Os prompts passaram a limitar a área de análise, a quantidade de ocorrências e o tamanho das respostas.

Terceira etapa — Padronização das respostas

Foram adicionadas estruturas JSON, identificadores e campos obrigatórios.

Quarta etapa — Validação de evidências

Foram incluídas regras para impedir suposições e classificações sem fundamentação.

Quinta etapa — Auditoria de consolidação

Foi preparado um teste específico para conferir duplicidades, rastreabilidade e indicadores.

A evolução demonstra o aprimoramento gradual das instruções, mas não comprova que todos os problemas foram resolvidos.

12. Pendências para a próxima etapa
Para concluir a validação do Rumo ao Estrelato, ainda é necessário:
- [ ] Reexecutar a análise de segurança do TaskFlow.
- [ ] Verificar a classificação dos achados de autenticação e autorização.
- [ ] Reexecutar o cenário AgendaPro.
- [ ] Conferir a comunicação entre os especialistas.
- [ ] Verificar se recomendações são excluídas da contagem de ocorrências.
- [ ] Confirmar a deduplicação na consolidação.
- [ ] Executar a auditoria de indicadores do Teste 07.
- [ ] Conferir os cálculos matemáticos.
- [ ] Testar o envio de arquivos .txt e .json.
- [ ] Verificar se o conteúdo dos arquivos chega aos agentes.
- [ ] Registrar as entradas e saídas individuais dos agentes.
- [x] Guardar a saída do nó de indicadores.
- [x] Guardar o relatório final gerado pelo workflow.
- [ ] Repetir os testes após alterações nos prompts ou na lógica de consolidação.

13. Conclusão geral
Os testes realizados demonstraram que o Rumo ao Estrelato / CodeGuardian AI possui uma estrutura capaz de receber briefings, distribuir análises entre agentes especializados e produzir relatórios técnicos.

Entretanto, durante as avaliações, foram identificadas dificuldades relacionadas à precisão das respostas e à consolidação das informações.

Os principais problemas observados foram:
1. Classificação incorreta de informações ausentes como vulnerabilidades.
2. Recomendações confundidas com ocorrências.
3. Repetição de achados entre especialistas.
4. Indicadores inconsistentes.
5. Percentuais sem metodologia de cálculo.
6. Conclusões positivas sem evidências suficientes.
7. Dificuldade de preservar a rastreabilidade dos achados.
8. Necessidade de validar a deduplicação e o processamento de arquivos.
A principal evolução do processo foi o aprimoramento dos prompts, que passaram a exigir maior objetividade, evidências, identificadores únicos, classificação adequada e justificativas para os indicadores.

Também foi realizada uma inspeção documental da estrutura do workflow, identificando que os oito agentes previstos na especificação estão representados na exportação analisada.

Resultado consolidado: o projeto apresenta conformidade estrutural com a proposta de oito agentes, mas os testes de resposta identificaram pontos de melhoria na confiabilidade das análises e na consolidação dos resultados. Algumas correções foram solicitadas por meio de novos prompts, porém nem todas possuem execução posterior documentada que comprove sua resolução.

Portanto, o sistema não deve ser considerado integralmente validado apenas com base nos resultados registrados. É necessário concluir os testes pendentes e documentar as evidências de execução do workflow.

14. Referências utilizadas
- Especificação do projeto: 2. Projeto CodeGuardian AI (2).pdf.
- Exportação do workflow: Code guardian ai (v6 - LM Studio) (2).json.
- Registro de testes e respostas: Markdown colado(10).md.
Nota metodológica: este relatório diferencia testes executados, prompts preparados e inspeções documentais. Os cenários TaskFlow e AgendaPro são fictícios; os cenários simulados do Agreste Têxtil não devem ser interpretados como defeitos reais. Nenhuma correção foi considerada implementada sem evidência correspondente