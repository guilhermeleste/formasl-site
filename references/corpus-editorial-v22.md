# FORMA — Corpus editorial v2.2 (Semantic-Native Software & Split Multi-Repositório v3.0)

**Finalidade:** matriz textual e diagramática canônica para `formasl.org` (`pt-BR`, `en`, `zh-CN`), alinhada aos Documentos Estratégicos 01–03 (*Semantic-Native Software*, *Patrimônio Científico e Tecnológico*, *Arquitetura Integrada de Produtos*) e à topologia viva v3.0 nos repositórios GitHub do Forma.
**Princípios invariantes:** identidade visual v0.5/v0.6 integralmente preservada; horizontalidade estrita da categoria *Semantic-Native Software*; separação explícita entre fundamento formal (Agda `--safe`), patrimônio implementado e arquitetura comercial; zero uso de contagem de crates como argumento de profundidade; zero tags `.article-lead` vazias.

## I. Página Inicial (`index.html`)
### Software em que o significado é computável.
O software atual conta com infraestrutura elástica e modelos de IA capazes de gerar código e operar ferramentas, mas as regras e conceitos do negócio continuam espalhados entre bancos, código, documentos e prompts. O Forma reúne infraestrutura, inteligência e significado explícito na mesma arquitetura.

### 01. FRAGMENTAÇÃO DO SIGNIFICADO — Semantic Loss Tax
Em grande parte das aplicações, uma mesma regra aparece partida entre uma condição no código, uma coluna no banco, uma permissão de acesso e um documento externo. Manter tudo alinhado gera um custo contínuo de reconciliação que chamamos de Semantic Loss Tax, agravado quando agentes de IA passam a criar integrações e acionar operações.

### 02. RELAÇÕES COM PAPÉIS E IDENTIDADE — Metagrafo de incidência de papéis tipados
Muitos fatos do mundo real envolvem três, quatro ou mais participantes ao mesmo tempo. No metagrafo do FormaSL, uma atribuição reúne pessoa, conjunto de dados, projeto e ambiente numa única ocorrência identificável, sobre a qual outros atos e revisões podem se apoiar.

### 03. FORMASL — FormaSL
Em vez de espalhar consultas, regras lógicas, análises em grafo, transformações e controle de acesso por ferramentas sem ligação entre si, o FormaSL expressa essas operações sobre o mesmo modelo e preserva a diferença entre um dado encontrado, uma estimativa e uma decisão.

### 04. SEPARAÇÃO ENTRE .FSL E .FSP — Independência das realizações
Os arquivos .fsl definem os conceitos, regras e obrigações da aplicação. Os planos .fsp ligam essas exigências a motores locais, aos sistemas que a empresa já usa ou à nuvem, tanto em projetos novos quanto na modernização gradual de software existente.

### 05. MOTORES E PRODUTOS — Patrimônio e plataforma horizontal
Além da linguagem aberta, o Forma desenvolve motores de armazenamento, execução durável, mensageria, análise espacial e em grafos, rede permissionada, documentos, planilhas, síntese de regras e agentes.

### 06. CAPITAL SEMÂNTICO — Capital Semântico
Quando modelos de domínio, políticas regulatórias e resultados analíticos carregam condições claras de interpretação, outras aplicações e equipes conseguem reutilizá-los diretamente, acumulando conhecimento computável ao longo do tempo.

## II. Fundamentos (`fundamentos.html`)
- **A fragmentação do significado e a Semantic Loss Tax** Todo software representa regras e fatos de algum domínio. O problema raramente é falta de significado; é o modo como ele fica partido entre camadas que não conversam no mesmo nível.
- **Agentes situados observam o mesmo mundo de posições diferentes** O modelo de mundo do Forma parte de uma premissa simples: a realidade não se confunde com o que foi registrado sobre ela, e nenhum participante vê tudo ao mesmo tempo.
- **Separar o que foi afirmado do ato de afirmar** Uma Claim representa uma afirmação atribuível a um emissor, ligada a uma ocorrência, a um contexto e aos momentos em que valeu e em que foi gravada.
- **Relações com múltiplos participantes e referências entre relações** Grafos comuns ligam pares de nós; bancos relacionais costumam quebrar eventos com vários participantes em tabelas intermediárias. O FormaSL organiza o domínio num metagrafo de incidência de papéis tipados.
- **Manter resultados compreensíveis quando mudam de formato ou de sistema** Continuidade semântica é a exigência de que o resultado de uma operação conserve, diretamente ou por referência recuperável, as condições necessárias para saber o que ele significa e onde pode ser usado.

## III. FormaSL (`formasl.html`)
- **Operações diferentes produzem resultados de natureza diferente** Num projeto tradicional, consultar registros, aplicar regras dedutivas, rodar algoritmos de grafo e transformar estruturas costumam exigir linguagens e motores separados. O FormaSL reúne esses quatro regimes sobre a mesma representação lógica.
- **Elementos da linguagem, biblioteca padrão e ferramental** O FormaSL acompanha uma Standard Library (std::world e std::forma) com definições reutilizáveis de tempo, espaço, partes, valores monetários, normas, segurança, observação e comunicação. Bibliotecas inteiras de domínio, como o FormaPrivacy, são escritas diretamente sobre esses módulos.
- **Do código-fonte à execução com custo controlado** Antes de rodar, um programa passa por verificação estática e pela checagem de compatibilidade do plano de realização. Na execução, o núcleo utiliza estruturas algébricas próprias para junções relacionais, dedução incremental e manutenção estratificada de quatro estados epistêmicos.

## IV. Arquitetura (`arquitetura.html`)
- **Um mesmo contrato sobre diferentes realizações** A aplicação é dividida em quatro planos: contrato semântico, realização, execução e representação física. Os módulos .fsl concentram as definições e regras do domínio, sem carregar endereços de serviços, dialetos SQL ou detalhes de rede.
- **Conectar provedores sem entregar a eles o significado do domínio** Calcular uma geometria, gravar registros, chamar um modelo de IA ou acionar um sistema financeiro exigem capacidades distintas. Os planos .fsp declaram quais mecanismos cumprem cada requisito do programa.
- **Runtime previsível e repositórios desacoplados** O runtime avalia operações sobre dados e revisões determinados, registrando orçamento consumido, origem das entradas e condição de conclusão de cada cálculo.
- **Do armazenamento local à arquitetura de instruções FISA** Logs em disco, arquivos colunares, índices espaciais e estruturas em memória guardam e aceleram o acesso aos dados, sempre subordinados às identidades definidas no contrato semântico.
- **Entre autorizar um pedido e confirmar o efeito no mundo** Quando um software aciona um meio de pagamento, um ERP ou um equipamento físico, enviar a requisição não garante que ela chegou, e ficar sem resposta não prova que ela falhou.
- **Como as ofertas se encaixam sem impor pacote fechado** O Forma é uma infraestrutura horizontal: serve a diferentes setores e não reduz sua proposta a um único aplicativo vertical, a uma camada passiva de consulta nem a um controlador de prompts.

## V. Ecossistema — 21 Componentes Verificados (`ecossistema.html` & `componente/*.html`)
Uma aplicação documental pode usar apenas FormaSL, FormaFS e FDOC; uma operação distribuída pode combinar FormaKV, Continuum, Messaging e Orchestrator. Os perfis abaixo descrevem o papel técnico e os limites atuais de cada um dos 21 componentes mantidos nos repositórios do projeto.

### Forma Registry (`componente/registry.html` · `forma-registry`)
- **Resumo:** Serviço de publicação assinada, auditoria de transparência e resolução de dependências para pacotes FormaSL.
- **Função:** O Forma Registry identifica, versiona e distribui pacotes .fsl, bibliotecas de domínio, teorias e contratos de realização.
- **Integração:** Toda verificação criptográfica, pós-quântica e semântica dos pacotes baixados roda nas regras do núcleo da linguagem (Camada 0).
- **Alcance e limites:** A distribuição verificável de pacotes já existe em código; a camada comercial do mercado de ativos entra de forma gradual.

### FormaPrivacy (`componente/privacy.html` · `forma-privacy`)
- **Resumo:** Biblioteca aberta de privacidade e proteção de dados escrita inteiramente em FormaSL (Apache-2.0), cobrindo dez regimes regulatórios.
- **Função:** O FormaPrivacy modela conceitos, bases legais, obrigações, impacto de exclusão e regras de transferência internacional de dados pessoais usando apenas módulos .fsl.
- **Integração:** Apoia-se nos módulos padrão de std::world e executa consultas, inferências, cenários e autorizações direto no motor normal do FormaSL.
- **Alcance e limites:** É uma ferramenta de engenharia e análise formal de conformidade, não parecer jurídico nem certificação oficial.

### FISA & Hardware RTL (`componente/fisa.html` · `forma-fisa`)
- **Resumo:** Conjunto de instruções voltado às operações do FormaSL, com tradução determinística e implementação de referência em Verilog.
- **Função:** A FISA (Forma Instruction Set Architecture) especifica instruções de baixo nível pensadas para manipular ocorrências do metagrafo, codificar chaves estruturais, calcular hashes e controlar a execução.
- **Integração:** Consome programas traduzidos a partir da Camada 0 e participa dos testes diferenciais no repositório de integração.
- **Alcance e limites:** Trata-se de especificação, compilação e RTL verificados em simulação, não de um processador físico já fabricado comercialmente.

### FormaGraph Engine (`componente/formagraph.html` · `FormaSL`)
- **Resumo:** Motor de algoritmos de grafos e redes neurais sobre grafos (GNNs) integrado às operações analíticas do FormaSL.
- **Função:** O FormaGraph Engine executa cálculos estruturais e modelos de aprendizado sobre redes dentro da família de operações analyze.
- **Integração:** Conecta-se ao regime analyze da Camada 0 e aos datasets versionados do FormaLake.
- **Alcance e limites:** É o motor matemático de análise, distinto do Forma Graph UI usado para visualização em tela.

### Forma Spatial & Perception (`componente/spatial.html` · `forma-spatial`)
- **Resumo:** Cálculo geométrico e geodésico, construção de grafos espaciais, admissão de percepção visual e projeção em mapas 2D, cenas 3D e globo.
- **Função:** O componente espacial liga entidades e regiões declaradas em FormaSL a sistemas de coordenadas, geometrias, grafos urbanos e leituras vindas de sensores ou visão computacional.
- **Integração:** Atua como provedor especializado conectado pela fronteira MRS e entrega grafos espaciais compatíveis com o motor analítico da Camada 0.
- **Alcance e limites:** Uma região do domínio não se reduz à sua geometria, e as projeções 3D não pretendem substituir motores gráficos voltados a jogos ou cinema.

### Forma Intelligence (`componente/intelligence.html` · `forma-intelligence-v0.2`)
- **Resumo:** Linha de pesquisa experimental sobre treinamento e uso de modelos de aprendizado com dados, contratos e aplicações FormaSL.
- **Função:** O Forma Intelligence estuda em que condições a estrutura explícita do FormaSL — papéis, identidade de relações, autoria, tempo e proveniência — ajuda no treinamento ou na operação de modelos aprendidos.
- **Integração:** Informa como modelos externos ou locais são acoplados ao Forma Agent, ao Genesis e às operações analíticas da plataforma.
- **Alcance e limites:** É uma frente de pesquisa; o Forma não anuncia um modelo fundacional comercial próprio concluído.

### FormaKV (`componente/formakv.html` · `FormaKV`)
- **Resumo:** Motor embarcado de armazenamento chave-valor com log write-ahead por épocas, segmentos imutáveis verificados e recuperação previsível.
- **Função:** O FormaKV guarda bytes com durabilidade e recuperação determinística. Ele é ligado diretamente ao binário da aplicação, sem exigir processo servidor separado nem protocolo de rede.
- **Integração:** Serve de base física para a camada de storage do FormaSL, para as filas do Forma Messaging, para o diário do Continuum e para estruturas CSR de incidência do metagrafo.
- **Alcance e limites:** Não é um banco de dados cliente-servidor completo nem interpreta esquemas ou consultas por conta própria.

### FormaFS (`componente/formafs.html` · `forma-data`)
- **Resumo:** Núcleo de recursos persistentes que mantém identidade, estados e histórico de versões independentes do caminho físico do arquivo.
- **Função:** O FormaFS cuida de recursos duráveis cuja identidade precisa continuar a mesma ao longo de revisões e mudanças de infraestrutura.
- **Integração:** Fornece a camada de identidade e versionamento usada pelo FormaLake e pelo armazenamento documental do FDOC.
- **Alcance e limites:** Não pretende substituir um sistema de arquivos POSIX de uso geral do sistema operacional.

### FormaLake (`componente/formalake.html` · `forma-data`)
- **Resumo:** Organização de datasets versionados e cargas analíticas com rastreabilidade entre os dados de origem e os resultados de analyze.
- **Função:** O FormaLake estrutura conjuntos de dados para que análises estatísticas, grafos e relatórios saibam exatamente sobre qual revisão e sob quais condições foram calculados.
- **Integração:** Alimenta o FormaGraph Engine, rotinas analíticas e camadas de visualização mantendo a cadeia de origem acessível.
- **Alcance e limites:** Arquivos exportados para ferramentas externas são tratados como projeções derivadas, não como nova fonte autoritativa.

### MRS Backplane (`componente/mrs.html` · `forma-backplane`)
- **Resumo:** Plano mínimo de realização externa que liga contratos .fsl e .fsp a provedores, APIs e instrumentos fora do runtime.
- **Função:** O MRS (Minimal Realization Backplane) organiza a conversa entre uma aplicação FormaSL e sistemas externos como meios de pagamento, ERPs, sensores ou serviços de nuvem.
- **Integração:** Executa na prática os vínculos descritos nos planos .fsp, trabalhando ao lado do Forma Continuum e dos adaptadores da Camada 0.
- **Alcance e limites:** Controla a fronteira, os recibos e o registro de incerteza, mas não elimina falhas ou lentidão do serviço externo.

### Forma Continuum (`componente/continuum.html` · `forma-continuum`)
- **Resumo:** Motor de execução durável com diário gravado antes do envio externo e retomada determinística após quedas ou esperas longas.
- **Função:** O Forma Continuum conduz processos que duram minutos, dias ou semanas e precisam atravessar aprovações humanas, respostas externas e reinícios de máquina sem perder o pé.
- **Integração:** Liga decisões tomadas em FormaSL ao backplane MRS, às filas do Forma Messaging e aos gatilhos reativos de estado.
- **Alcance e limites:** Cuida da durabilidade e retomada de fluxos de trabalho; a reconciliação contínua entre vários hosts cabe ao Forma Orchestrator.

### Forma Messaging (`componente/messaging.html` · `forma-messaging`)
- **Resumo:** Substrato de mensageria tipada com envelopes que preservam origem e base causal, operando da memória local a clusters replicados.
- **Função:** O Forma Messaging transporta comandos e eventos entre módulos, serviços e agentes conservando os metadados necessários para saber de onde cada mensagem veio e a que estado ela responde.
- **Integração:** Não depende do Continuum para funcionar: usa apenas a lei de diário da Camada 0 e o FormaKV, podendo ser adotado sozinho.
- **Alcance e limites:** Na versão v0.1 do perfil replicado A3, o cluster usa primário único com promoção coordenada externamente.

### Forma Orchestrator & FSEO (`componente/orchestrator.html` · `forma-orchestrator`)
- **Resumo:** Coordenação contínua que compara estado desejado e estado observado entre múltiplos hosts, junto à avaliação particionada FSEO.
- **Função:** Enquanto o Continuum acompanha um fluxo passo a passo, o Forma Orchestrator mantém sistemas contínuos próximos da condição desejada ao longo do tempo.
- **Integração:** Apoia-se nos contratos da Camada 0 e forma a base operacional de gerenciamento da Forma Platform e da Forma Cloud.
- **Alcance e limites:** Cada perfil de distribuição multi-host opera dentro das topologias e matrizes de teste já verificadas.

### Forma Network (`componente/network.html` · `forma-network`)
- **Resumo:** Rede distribuída e blockchain permissionada programável em FormaSL, com consenso Mysticeti para estado compartilhado entre instituições.
- **Função:** A Forma Network permite que participantes independentes mantenham registros e executem transições sob contratos FormaSL numa rede compartilhada.
- **Integração:** Vive fora da Camada 0 para não impor dependências pesadas de P2P a quem usa o FormaSL localmente ou em nuvem comum.
- **Alcance e limites:** O consenso entre validadores garante ordem comum e integridade dos registros, mas não torna verdadeiro o conteúdo de uma afirmação.

### Forma Semantic UI (`componente/semantic-ui.html` · `forma-semantic-ui`)
- **Resumo:** Plataforma de apresentação que leva dados do FormaSL à tela preservando vínculo com a origem, estado de completude e invalidação automática.
- **Função:** O Forma Semantic UI define o protocolo, a geração verificada de código cliente-servidor e o runtime que ligam aplicações FormaSL às interfaces gráficas.
- **Integração:** Conecta o estado reativo da Camada 0 aos pacotes web do Forma UI, ao Graph UI, ao Forma Workspace e à interface do Forma Agent.
- **Alcance e limites:** Exibir um dado ou interagir com um controle visual não altera por conta própria o estado autoritativo do sistema.

### Forma UI & Adapters (`componente/forma-ui.html` · `forma-surfaces`)
- **Resumo:** Componentes web reativos e adaptadores para SolidJS e React construídos sobre o protocolo do Forma Semantic UI.
- **Função:** O Forma UI reúne os pacotes de cliente e adaptadores de frontend usados para montar aplicações web conectadas ao FormaSL.
- **Integração:** Consome diretamente os contratos de superfície e o servidor de aplicação do Forma Semantic UI.
- **Alcance e limites:** Cuida da experiência de uso, acessibilidade e atualização de tela; regras de negócio continuam fora dos componentes visuais.

### Forma Graph UI (`componente/graph-ui.html` · `forma-semantic-ui`)
- **Resumo:** Exploração visual interativa do metagrafo, exibindo ocorrências N-árias, papéis dos participantes e Claims associadas.
- **Função:** O Forma Graph UI permite navegar visualmente pelas estruturas do metagrafo quando tabelas comuns não mostram bem como várias entidades e decisões se conectam.
- **Integração:** Funciona sincronizado com o Forma Semantic UI: selecionar um nó no grafo atualiza tabelas, documentos ou painéis laterais sobre o mesmo referente.
- **Alcance e limites:** Faz apenas visualização e navegação interativa; cálculos e modelos em grafo rodam no FormaGraph Engine.

### FDOC (`componente/fdoc.html` · `forma-surfaces`)
- **Resumo:** Documentos com identidade, controle de versão, intercâmbio com .docx e distinção clara entre rascunho, sugestão de IA, revisão e aprovação.
- **Função:** O FDOC trata documentos técnicos, contratos e relatórios operacionais como artefatos estruturados que conversam com o restante do sistema, e não apenas como arquivos estáticos.
- **Integração:** É um dos pilares do Forma Workspace para usuários finais e também pode ser embutido em sistemas de terceiros que precisem de fluxos documentais auditáveis.
- **Alcance e limites:** Qualquer pessoa pode editar e revisar documentos sem precisar conhecer a sintaxe do FormaSL.

### FSheet (`componente/fsheet.html` · `forma-surfaces`)
- **Resumo:** Planilhas conectadas ao modelo semântico, com identidade estável para células e fórmulas que não quebram ao reorganizar a grade.
- **Função:** O FSheet (Forma Sheet) preserva a praticidade da grade de cálculo, mas evita que o sentido dos dados dependa apenas de coordenadas visuais frágeis como A1 ou C14.
- **Integração:** Forma ao lado do FDOC a suíte Forma Workspace e oferece conectores controlados para ler e alimentar aplicações FormaSL.
- **Alcance e limites:** Mudar o layout visual é livre, mas alterações que afetam dados compartilhados passam pelas regras de admissão do contrato.

### Forma Genesis (`componente/genesis.html` · `forma-genesis`)
- **Resumo:** Motor de busca e avaliação determinística de regras candidatas no runtime real do FormaSL, apoiando evolução e modernização de software.
- **Função:** O Forma Genesis apoia a construção e a evolução assistida de módulos FormaSL combinando síntese estrutural e verificação rigorosa.
- **Integração:** Integra FormaSL, camadas de dados e superfícies visuais, servindo aos fluxos de engenharia da Forma Platform e do Forma Agent.
- **Alcance e limites:** A busca determinística funciona sobre espaços de regras delimitados; a automação completa de engenharia reversa em sistemas grandes avança por etapas.

### Forma Agent & Harness (`componente/agent.html` · `forma-agent`)
- **Resumo:** Produto de agentes e infraestrutura incorporável governados por contratos FormaSL, com memória estruturada e simulação prévia de ações.
- **Função:** O Forma Agent atua em duas frentes: como aplicação direta para pessoas e equipes trabalharem com agentes e como infraestrutura (harness, SDKs e APIs) para embutir agentes governados em outros softwares.
- **Integração:** É construído sobre os próprios motores da plataforma: FormaSL, FormaKV, Continuum, Messaging, MRS, FDOC, FSheet e Semantic UI.
- **Alcance e limites:** O Forma Agent é um dos produtos construídos sobre o Forma, não a definição inteira da empresa ou da plataforma.

