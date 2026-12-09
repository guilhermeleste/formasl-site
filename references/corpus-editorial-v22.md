# FORMA — Corpus editorial v2.2 (Semantic-Native Software & Split Multi-Repositório v3.0)

**Finalidade:** matriz textual e diagramática canônica para `formasl.org` (`pt-BR`, `en`, `zh-CN`), alinhada aos Documentos Estratégicos 01–03 (*Semantic-Native Software*, *Patrimônio Científico e Tecnológico*, *Arquitetura Integrada de Produtos*) e à topologia viva v3.0 nos repositórios GitHub do Forma.
**Princípios invariantes:** identidade visual v0.5/v0.6 integralmente preservada; horizontalidade estrita da categoria *Semantic-Native Software*; separação explícita entre fundamento formal (Agda `--safe`), patrimônio implementado e arquitetura comercial; zero uso de contagem de crates como argumento de profundidade; zero tags `.article-lead` vazias.

## I. Página Inicial (`index.html`)
### A próxima abstração do software.
O software moderno conquistou infraestrutura elástica e inteligência probabilística, mas continua fragmentando o próprio significado. O Forma inaugura a categoria Semantic-Native Software: aplicações em que relações, afirmações situadas, regras e autoridade fazem parte da computação.

### 01. O PROBLEMA ESTRUTURAL — Semantic Loss Tax
No software convencional, uma mesma regra de domínio se espalha por código, colunas de banco, políticas de acesso, documentos e prompts de IA. A cada integração — ou a cada ação de um agente — equipes e sistemas pagam a Semantic Loss Tax: o custo recorrente de reconstruir distinções que a arquitetura descartou.

### 02. ESTRUTURA LÓGICA — Metagrafo de incidência de papéis tipados
O mundo real não se resume a pares binários sem contexto. No metagrafo de incidência de papéis tipados do FormaSL, uma ocorrência reúne múltiplos participantes em papéis explícitos — e pode ela própria ser objeto de uma Claim, avaliação, política ou revisão temporal.

### 03. SIGNIFICADO COMPUTÁVEL — FormaSL
O FormaSL unifica quatro regimes computacionais — consulta, raciocínio, análise e transformação — com validação, governança, cenários hipotéticos e revisão bitemporal, sem colapsar predição em fato nem derivação em decisão autorizada.

### 04. SEPARAÇÃO .FSL / .FSP — Independência das realizações
A fonte semântica (.fsl) define o que a aplicação significa; os planos de realização (.fsp) e o backplane MRS vinculam requisitos a motores locais, sistemas legados do cliente ou serviços distribuídos — viabilizando tanto construção greenfield quanto Modernização Semântica progressiva.

### 05. DO SILÍCIO ÀS SUPERFÍCIES — Patrimônio e plataforma horizontal
De provas formais em Agda e hardware RTL FISA a persistência FormaKV, execução durável Continuum, mensageria pós-quântica, rede Mysticeti, bibliotecas como FormaPrivacy, superfícies epistêmicas, síntese Genesis e Forma Agent: motores autônomos e combináveis sobre a mesma base.

### 06. GRAVIDADE SEMÂNTICA — Capital Semântico
Quando ontologias, políticas, contratos de domínio e resultados situados permanecem computáveis e verificáveis, deixam de ser custo descartável de integração e se tornam capital semântico reutilizável entre equipes, agentes e organizações.

## II. Fundamentos (`fundamentos.html`)
- **A quarta abstração computacional.** O cloud-native tornou a infraestrutura programável; o AI-native incorporou modelos capazes de interpretar linguagem, gerar código e acionar ferramentas. Mas ambos continuam operando sobre arquiteturas que não preservam o significado formal daquilo que executam.
- **Agentes situados no tempo e no espaço.** O modelo de mundo do Forma parte de um axioma realista: a realidade existe independentemente do que qualquer sistema registra sobre ela, e nenhum observador possui acesso onisciente.
- **O ato de afirmar tem identidade própria.** No FormaSL, uma Claim formaliza um ato situado e atribuível de afirmação: quem emitiu, sobre qual ocorrência relacional, com qual base, em que contexto e sob quais instantes de validade e registro.
- **Incidência de papéis tipados e ordem superior.** Grafos de propriedades comuns ligam pares de nós com arestas binárias; tabelas relacionais espalham eventos complexos por chaves artificiais. O FormaSL opera sobre um metagrafo de incidência de papéis tipados.
- **Nenhuma fronteira apaga silenciosamente o sentido.** Continuidade Semântica é a lei arquitetural segundo a qual toda operação deve manter recuperáveis — diretamente, por referência ou por derivação reconstruível — as qualificações exigidas para interpretar e reutilizar legitimamente seu resultado.

## III. FormaSL (`formasl.html`)
- **Quatro regimes. Estatutos inconfundíveis.** Em arquiteturas tradicionais, consultar dados, rodar regras dedutivas, inferir com modelos estatísticos/GNNs e transformar esquemas exigem quatro linguagens e quatro motores desconectados. O FormaSL unifica esses quatro regimes sobre o mesmo metagrafo sem achatar a natureza de seus resultados.
- **Vocabulário formal e patrimônio reutilizável.** Além das construções nucleares da linguagem, o FormaSL distribui uma Standard Library (std::world::* e std::forma::*) para tempo, espaço, mereologia, valores monetários, normatividade, segurança, observação, dinâmica e comunicação — base sobre a qual bibliotecas de domínio como o FormaPrivacy são escritas inteiramente em .fsl.
- **Rigor na compilação e previsibilidade na execução.** O núcleo da Camada 0 combina verificação estática rigorosa com motores algébricos especializados — incluindo junções ótimas de pior caso (Free Join sobre estruturas COLT com Galloping Leapfrog), avaliação Semi-Naive disjunta e manutenção incremental estratificada (DRed) com estado epistêmico de quatro valores.

## IV. Arquitetura (`arquitetura.html`)
- **O contrato semântico governa; os mecanismos servem.** As fontes .fsl estabelecem conceitos, relações N-árias, políticas, invariantes e contratos operacionais da aplicação. Como essa definição não embute detalhes acidentais de drivers, bancos ou endpoints HTTP, a mesma aplicação pode evoluir sua infraestrutura sem reescrever regras de domínio.
- **Compatibilidade provada antes de operar.** Um plano de realização (.fsp) declara quais provedores concretos atenderão cada capacidade exigida pelo módulo .fsl — armazenamento, cálculo espacial, inferência externa, mensageria ou atuação sobre APIs.
- **Avaliação determinística com completude explícita.** O runtime avalia aplicações sobre snapshots e entradas tipadas com controle estrito de orçamento (gas), rastreamento de proveniência e invalidação reativa de dependências.
- **Dos portadores CSR ao RTL em Verilog.** Tabelas, logs write-ahead, estruturas colunares, índices R-tree e circuitos digitais realizam fisicamente os artefatos semânticos sem jamais substituir sua autoridade lógica.
- **Autorizar, solicitar e observar nunca se confundem.** No mundo real, redes falham, serviços externos demoram e respostas se perdem após o efeito já ter sido consumado. O Forma trata cada passagem na fronteira externa como um ato semântico distinto.
- **Fundação aberta. Plataforma horizontal.** O Forma não é uma aplicação vertical isolada, uma camada passiva de BI nem um wrapper de agentes. Sua arquitetura comercial combina uma fundação aberta completa para desenvolvedores independentes com produtos horizontais autônomos e componíveis.

## V. Ecossistema — 21 Componentes Verificados (`ecossistema.html` & `componente/*.html`)
Nenhum produto ou realização substitui a autoridade dos contratos FormaSL — e nenhuma organização precisa contratar todo o portfólio para capturar valor. Da construção greenfield à Modernização Semântica de sistemas legados, cada família abaixo opera com fronteiras explícitas de maturidade e verificação.

### Forma Registry (`componente/registry.html` · `forma-registry`)
- **Resumo:** Infraestrutura criptográfica de publicação, auditoria transparente e resolução de pacotes semânticos — base técnica do Forma Exchange.
- **Função:** O Forma Registry provê identidade, versionamento imutável, assinatura e distribuição de pacotes .fsl, bibliotecas de domínio, teorias e contratos de realização.
- **Integração:** Toda regra de verificação criptográfica, pós-quântica e de integridade semântica é delegada estritamente à Camada 0 do FormaSL.
- **Alcance e limites:** Separa a infraestrutura técnica de registro verificável da operação comercial progressiva do mercado de ativos.

### FormaPrivacy (`componente/privacy.html` · `forma-privacy`)
- **Resumo:** Biblioteca semântica computável de domínio em FormaSL puro (Apache-2.0) cobrindo 10 regimes globais e setoriais de proteção de dados.
- **Função:** O FormaPrivacy (forma.privacy v1.0.0) formaliza conceitos, relações, obrigações, impacto de eliminação e políticas de privacidade diretamente em FormaSL puro, sem runtime nem persistência próprios.
- **Integração:** Compõe-se diretamente sobre std::world::* e executa todas as consultas, inferências, simulações e autorizações no motor padrão da Camada 0.
- **Alcance e limites:** Formaliza recortes estruturais de engenharia de privacidade; não substitui aconselhamento nem certificação jurídica humana.

### FISA & Hardware RTL (`componente/fisa.html` · `forma-fisa`)
- **Resumo:** Arquitetura de conjunto de instruções semânticas com lowering determinístico a partir do FormaSL e implementação de referência em RTL Verilog.
- **Função:** A FISA (Forma Instruction Set Architecture) define um conjunto congelado de instruções voltado às operações fundamentais do metagrafo, codificação estrutural de chaves, hashing criptográfico e controle de avaliação.
- **Integração:** Recebe programas reduzidos pela Camada 0 e comprova equivalência comportamental por testes diferenciais no pipeline de integração.
- **Alcance e limites:** Patrimônio de especificação, lowering e RTL verificado em simulação — não um chip comercial já fabricado em volume.

### FormaGraph Engine (`componente/formagraph.html` · `FormaSL`)
- **Resumo:** Motor de algoritmos estruturais em grafos e redes neurais para grafos (GNNs) operando sobre projeções governadas do metagrafo N-ário.
- **Função:** O FormaGraph Engine executa análises estruturais e aprendizado relacional dentro da família de operações analyze do FormaSL.
- **Integração:** Integra-se nativamente ao regime analyze da Camada 0 e à ponte de continuidade analítica do FormaLake.
- **Alcance e limites:** Grafo analítico computacional e metagrafo semântico não são idênticos; escala e cobertura variam por família algorítmica.

### Forma Spatial & Perception (`componente/spatial.html` · `forma-spatial`)
- **Resumo:** Realização espacial, grafos urbanos/geométricos City2Graph, percepção multimodal admitida e projeção 2D/3D/Globo com correspondência reversa.
- **Função:** O repositório forma-spatial trata espaço, topologia e percepção física como cidadãos computacionais governados por contratos FormaSL, e não apenas como coordenadas soltas em bancos externos.
- **Integração:** Opera na Camada 1A sobre a fronteira MRS, fazendo lowering sem perda de grafos espaciais para os portadores analíticos da Camada 0.
- **Alcance e limites:** Separa rigorosamente o referente espacial do domínio de suas múltiplas geometrias e superfícies de renderização.

### Forma Intelligence (`componente/intelligence.html` · `forma-intelligence-v0.2`)
- **Resumo:** Programa experimental pré-registrado sobre treinamento e representações de modelos aprendidos a partir de dados, contratos e aplicações FormaSL.
- **Função:** O Forma Intelligence investiga como a estrutura rica do FormaSL — papéis tipados, identidade de ocorrências, proveniência, bitemporalidade e fronteiras epistêmicas — pode informar o treinamento e o condicionamento de modelos de aprendizado.
- **Integração:** Alimenta a engenharia de inteligência da plataforma, o uso de GNNs escopadas e o acoplamento seguro entre modelos probabilísticos e verificação formal.
- **Alcance e limites:** Linha ativa de pesquisa científica; o Forma não reivindica um modelo fundacional comercial próprio concluído.

### FormaKV (`componente/formakv.html` · `FormaKV`)
- **Resumo:** Motor embarcado durável de armazenamento chave-valor com WAL por épocas, segmentos selados CRC32C/BLAKE3 e portadores físicos CSR de incidência.
- **Função:** O FormaKV é o motor de persistência embarcado do ecossistema: vinculado diretamente como biblioteca ao processo hospedeiro, sem socket obrigatório nem daemon intermediário.
- **Integração:** Serve de substrato físico para a porta de storage do FormaSL, para os streams do Forma Messaging, para o diário do Continuum e para portadores CSR de incidência de papéis.
- **Alcance e limites:** Não é um banco de dados autônomo com linguagem de consulta própria nem define esquemas de negócio.

### FormaFS (`componente/formafs.html` · `forma-data`)
- **Resumo:** Kernel de recursos semânticos persistentes com identidade estável, máquina de estados, versões e referências independentes de caminho físico.
- **Função:** O FormaFS gerencia recursos duráveis cuja identidade lógica não pode depender de um caminho de diretório, URL temporária ou bucket de objeto específico.
- **Integração:** Fornece a fundação de identidade e evolução de recursos sobre a qual o FormaLake, o FDOC e pipelines de dados operam.
- **Alcance e limites:** Foca em identidade semântica, versionamento e governança de recursos — não em substituir sistemas de arquivos POSIX de sistema operacional.

### FormaLake (`componente/formalake.html` · `forma-data`)
- **Resumo:** Infraestrutura de datasets versionados, cargas analíticas e Continuidade Analítica entre contratos FormaSL, execuções analyze e exportações.
- **Função:** O FormaLake organiza conjuntos de dados analíticos e observacionais para que nenhuma análise ou modelo perca a referência exata à revisão e às condições epistêmicas dos dados consumidos.
- **Integração:** Abastece o FormaGraph Engine, workloads analíticos e superfícies de apresentação (formalake-presentation) com proveniência fim a fim.
- **Alcance e limites:** Exportações e projeções analíticas são tratadas como visões derivadas sob contrato, nunca como substitutas silenciosas da fonte autoritativa.

### MRS Backplane (`componente/mrs.html` · `forma-backplane`)
- **Resumo:** Minimal Realization Backplane: fronteira governada que vincula requisitos .fsl/.fsp a provedores externos com provas de efeito e observação.
- **Função:** O MRS (Minimal Realization Backplane), mantido em forma-backplane, é o plano mínimo e verificável de integração entre o runtime semântico e qualquer mecanismo externo — APIs de pagamento, ERPs, sensores, modelos de IA ou serviços de infraestrutura.
- **Integração:** Materializa em execução os vínculos declarados nos arquivos .fsp, trabalhando em conjunto com o Forma Continuum e os adaptadores de efeito da Camada 0.
- **Alcance e limites:** Governa a fronteira, a conformidade e a evidência da interação; não elimina a latência nem as falhas intrínsecas do serviço externo.

### Forma Continuum (`componente/continuum.html` · `forma-continuum`)
- **Resumo:** Motor de execução durável com diário append-only registro-antes-da-entrega, compare-and-set e replay determinístico após falhas.
- **Função:** O Forma Continuum sustenta fluxos operacionais de longa duração que atravessam esperas assíncronas, aprovações humanas, chamadas externas e reinicializações de infraestrutura.
- **Integração:** Conecta decisões admitidas no FormaSL ao backplane MRS e aos canais do Forma Messaging.
- **Alcance e limites:** Garante durabilidade, ordenação local e retomada determinística do processo; não substitui a reconciliação contínua de frota do Orchestrator.

### Forma Messaging (`componente/messaging.html` · `forma-messaging`)
- **Resumo:** Substrato de mensageria tipada (formasl.messaging/v1) com envelopes causais, perfis A0–A3 sobre FormaKV e TLS 1.3 pós-quântico híbrido.
- **Função:** O Forma Messaging realiza a comunicação assíncrona entre módulos, nós e agentes sem rebaixar mensagens a payloads opacos desprovidos de contexto semântico.
- **Integração:** Autônomo na Camada 1A: depende apenas da lei de journal da Camada 0 e do FormaKV, podendo ser consumido independentemente do Continuum.
- **Alcance e limites:** No perfil A3 v0.1, a replicação por quórum utiliza modelo single-primary com promoção externa controlada.

### Forma Orchestrator & FSEO (`componente/orchestrator.html` · `forma-orchestrator`)
- **Resumo:** Coordenador operacional contínuo level-triggered, distribuição multi-host governada (M2) e avaliação semântica particionada (FSEO).
- **Função:** O Forma Orchestrator coordena mundos operacionais contínuos comparando o estado declarado pelos contratos com as observações efetivamente recolhidas da infraestrutura.
- **Integração:** Opera sobre os contratos da Camada 0 e serve de base técnica para o gerenciamento operacional da Forma Platform e da Forma Cloud.
- **Alcance e limites:** Mecanismos de reconciliação, despacho M2 e particionamento FSEO possuem matrizes de testemunho específicas por topologia.

### Forma Network (`componente/network.html` · `forma-network`)
- **Resumo:** Rede e blockchain permissionada programável em FormaSL, com consenso BFT/DAG Mysticeti e nós executáveis para estado compartilhado entre organizações.
- **Função:** A Forma Network permite que múltiplas instituições operem um mundo semântico compartilhado sem entregar a custódia unilateral da base a um único participante central.
- **Integração:** Isolada na Camada 1A para manter o núcleo FormaSL leve e livre de dependências P2P, consumindo a Camada 0 como autoridade semântica.
- **Alcance e limites:** Acordo entre validadores ordena e autentica registros; consenso criptográfico não transforma automaticamente uma Claim em verdade empírica.

### Forma Semantic UI (`componente/semantic-ui.html` · `forma-semantic-ui`)
- **Resumo:** Plataforma de superfícies que leva resultados do FormaSL à interface preservando referentes, estados epistêmicos, codegen verificado e invalidação por base.
- **Função:** O Forma Semantic UI (SUI), mantido no repositório dedicado forma-semantic-ui, define o núcleo epistêmico, o protocolo cliente-servidor, a geração verificada de código e o runtime de apresentação do ecossistema.
- **Integração:** Conecta o runtime reativo da Camada 0 às superfícies web, ao Forma Workspace, ao Forma Agent UI e a aplicações de terceiros.
- **Alcance e limites:** Renderizar ou atualizar a interface jamais constitui autoridade semântica nem write-back universal implícito.

### Forma UI & Adapters (`componente/forma-ui.html` · `forma-surfaces`)
- **Resumo:** Pacotes web reativos e adaptadores de frontend (@forma/solid, @forma/react e kits epistêmicos) para construir aplicações sobre o Semantic UI.
- **Função:** Forma UI e seus adaptadores fornecem as bibliotecas de componentes, tabelas, formulários, inspetores de proveniência e bindings reativos para interfaces web conectadas ao FormaSL.
- **Integração:** Consome o protocolo e os schemas gerados pelo Forma Semantic UI e pelo formasl-app-server.
- **Alcance e limites:** Organiza ergonomia, acessibilidade e reatividade de cliente; regras de negócio não devem migrar para componentes visuais.

### Forma Graph UI (`componente/graph-ui.html` · `forma-semantic-ui`)
- **Resumo:** Visualização e exploração interativa do metagrafo N-ário, preservando nós de ocorrência, papéis tipados e incidência de ordem superior.
- **Função:** O Forma Graph UI resolve o desafio visual específico da Computação Semântica: permitir que humanos naveguem por relações N-árias, Claims sobre relações e cadeias de proveniência sem perder legibilidade.
- **Integração:** Opera acoplado ao Forma Semantic UI, compartilhando seleção de referentes com painéis Forma UI, FDOC e diagnósticos da Platform.
- **Alcance e limites:** É estritamente superfície de exploração visual — distinta do motor algorítmico e de GNNs FormaGraph Engine.

### FDOC (`componente/fdoc.html` · `forma-surfaces`)
- **Resumo:** Documentos semânticos computáveis com identidade, checkpoints, interoperabilidade .docx e governança entre autoria humana, IA e ratificação.
- **Função:** O FDOC (FDOC 1.0 em forma-surfaces) transforma documentos técnicos, normativos e operacionais em artefatos computáveis diretamente conectados a Claims e referentes do FormaSL.
- **Integração:** Integra o futuro produto Forma Workspace para usuários finais e também pode ser incorporado como motor documental em aplicações de terceiros.
- **Alcance e limites:** Valor imediato de edição e governança documental sem obrigar o usuário cotidiano a programar manualmente em .fsl.

### FSheet (`componente/fsheet.html` · `forma-surfaces`)
- **Resumo:** Planilhas computáveis com identidade estável de células, motor de cálculo tipado e vínculo direto com relações e consultas FormaSL.
- **Função:** O FSheet (Forma Sheet em forma-surfaces) reinventa a planilha como superfície semântica computável, preservando a familiaridade da grade sem herdar a fragilidade de coordenadas puramente posicionais como A1:B12.
- **Integração:** Compõe com o FDOC a suíte Forma Workspace e expõe conectores bidirecionais controlados com programas FormaSL.
- **Alcance e limites:** A posição visual na tela serve à leitura humana; mutações que afetam fontes compartilhadas exigem transição admitida pelo contrato.

### Forma Genesis (`componente/genesis.html` · `forma-genesis`)
- **Resumo:** Aplicação viva e motor de síntese semântica determinística que avalia candidatos de regras no runtime real do FormaSL para evolução e modernização.
- **Função:** O Forma Genesis (forma-genesis) é a infraestrutura de síntese semântica e evolução assistida de programas FormaSL.
- **Integração:** Consome FormaSL, FormaData e Forma Surfaces na Camada 2, alimentando fluxos de Semantic Engineering na Forma Platform e no Forma Agent.
- **Alcance e limites:** A síntese determinística opera sobre espaços estruturados e coortes verificáveis; a industrialização completa da modernização assistida é progressiva.

### Forma Agent & Harness (`componente/agent.html` · `forma-agent`)
- **Resumo:** Produto agêntico e infraestrutura incorporável governada por contratos .fsl/.fsp, com simulação contrafactual pré-voo e gate epistêmico de 4 valores.
- **Função:** O Forma Agent possui dupla natureza: é tanto um produto direto de inteligência para indivíduos e organizações quanto uma infraestrutura agêntica incorporável por SDKs, APIs e realizações a qualquer aplicação.
- **Integração:** Reutiliza integralmente os motores oficiais do Forma — FormaSL Layer 0, FormaKV, Continuum, Messaging, MRS, FDOC/FSheet e Semantic UI.
- **Alcance e limites:** O Forma Agent não é a totalidade do Forma — é uma aplicação e infraestrutura exemplar construída sobre a fundação horizontal Semantic-Native.

