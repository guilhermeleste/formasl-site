# Forma — site institucional

Fontes do site [formasl.org](https://formasl.org), em português, inglês e chinês simplificado.

HTML, CSS e JavaScript estáticos, com três páginas por idioma: Início (`index.html`), Conceitos (`conceitos.html`) e FormaSL (`formasl.html`). A documentação técnica não faz parte deste site enquanto a linguagem não for pública, e nenhum passo de build lê repositórios privados.

## Estrutura

```text
public-src/site/       páginas, estilos, texturas e fonte Inter (OFL)
scripts/build.py       monta dist/, com redirecionamentos, cabeçalhos e sitemap
scripts/validate.py    verifica idiomas, links, âncoras e referências privadas
scripts/smoke_http.py  smoke HTTP local
scripts/test_locale.js regressão da escolha de idioma
scripts/check_live.py  verificações HTTP de uma publicação, inclusive endereços antigos
scripts/deploy.sh      publicação controlada via Wrangler
tools/                 QA em Chromium, CSP e analytics
.github/workflows/     CI de validação e deploy manual
```

`dist/`, caches e credenciais não são versionados. Os relatórios em `evidence/` são históricos.

## Montar e verificar

Requisitos: Python 3.10+; Node.js 20+ para os testes de idioma e navegador.

```sh
python3 scripts/build.py --out dist --origin https://formasl.org
python3 scripts/smoke_http.py dist
node scripts/test_locale.js
python3 scripts/test_agent_policy.py
npm ci --prefix tools --ignore-scripts
node tools/node_modules/playwright/cli.js install chromium
node tools/qa_browser.cjs --directory dist --out .cache/browser-qa.json
node tools/csp_check.cjs
```

Sem `--origin`, o `robots.txt` impede a indexação.

## Endereços antigos

`scripts/build.py` gera `_redirects`. As páginas institucionais retiradas usam 301. Os endereços em `/docs` usam 302, porque a documentação pode voltar quando a linguagem for pública.

## Depois de publicar

`python3 scripts/check_live.py https://formasl.org` confere as páginas e os redirecionamentos. As publicações anteriores do projeto Pages mantêm endereços próprios em `*.pages.dev` e continuam servindo a documentação até serem removidas no painel da Cloudflare.

## CI e publicação

- `site-ci` roda em pushes, pull requests e acionamento manual. Valida as fontes, a montagem e a navegação em Chromium; não publica no Cloudflare.
- `Forma Cloudflare Pages (controlled deployment)` é acionado **somente manualmente** e permanece disponível para o backend Pages preservado.
- `wrangler.jsonc` configura a entrega **Workers Static Assets**, sem código de servidor: a configuração padrão publica somente `formasl-site-agent-preview`; `--env production` seleciona `formasl-site-public` e as rotas dos dois hosts públicos. Use Wrangler **4.156.0**. Nenhum push publica automaticamente.
- Depois do build e das verificações acima, `npx --yes wrangler@4.156.0 deploy --env ''` publica a prévia. A promoção `npx --yes wrangler@4.156.0 deploy --env production` exige autorização do operador e validação prévia; não desligue o Pages antes da troca. As rotas Workers são a chave de reversão para o backend preservado.
- O projeto Pages legado é `formasl-site`. Seu workflow manual usa os secrets `CLOUDFLARE_ACCOUNT_ID` e `CLOUDFLARE_API_TOKEN`, além da variável `CLOUDFLARE_PROJECT_NAME`.
- A política de agentes é gerada pelo build: permite busca e respostas por IA (`ai-input=yes`), mas veda treinamento (`ai-train=no`). O Bot Preference Sync deve permanecer desativado para não sobrepor `use=reference`; os controles de segurança da zona são administrados separadamente pelo MCP.
- Segredos ficam no GitHub Secrets ou no ambiente local, nunca no código. `.env.example` contém apenas os nomes e valores públicos de configuração.
- O gate `--release --translations-reviewed` exige aprovação humana das traduções. Não marque esse campo para contornar uma revisão pendente.
- Não modifique DNS, TLS ou os registros de e-mail Purelymail como parte de uma alteração de conteúdo.

Consulte `DEPLOY-CLOUDFLARE.md`, `GATES-E-RISCOS.md` e `ROLLBACK.md` para o procedimento de publicação e reversão. Faça prévia e verificação antes de promover uma nova versão.

## Analytics

A inicialização do Cloudflare Web Analytics pertence à zona: não adicione um segundo beacon manual ao HTML. Para uma verificação autorizada em produção:

```sh
node tools/check_analytics.cjs --base-url https://formasl.org --out .cache/analytics-qa.json
```

O runner exige envio real para o coletor same-origin com HTTP 204, sem duplicação ou erros de CORS. Confirme também a ingestão dos eventos pelo MCP do Cloudflare. Os acessos de QA não são evidência de audiência orgânica.
