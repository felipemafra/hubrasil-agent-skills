---
name: sei-hu-brasil
description: "Perfil de instalação do SEI 4.x numa unidade Ebserh/HU Brasil: órgão, unidades, atribuídos e regras locais."
version: 1.0.0
license: GPL-3.0
platforms: [windows, linux, macos]
tags: [sei, ebserh, hub-brasil, instalacao, perfil]
related_skills: [sei-brasil, bitwarden-vault, anonimizacao-lgpd]
---

# SEI 4.x na Rede Ebserh / HU Brasil — perfil de instalação

Complemento da skill genérica **`sei-brasil`**. Aqui fica só o que muda nesta instalação:
mecânica de login, `infra_hash`, iframes, mundo isolado e extração estão lá.

> **Placeholders.** Este repositório é público, então os valores da sua unidade aparecem
> como `<...>`. Preencha por variável de ambiente ou no seu fork — e não comite os valores
> reais: mapeamento de unidades internas não é informação para repositório público.

## Instância

```bash
export SEI_URL=https://<HOST-DO-SEI>            # ex.: https://sei.<dominio>.gov.br
export SEI_ORGAO="<SIGLA-DO-ORGAO>"             # substring de um item de #selOrgao
export SEI_ITEM_HINT="<termo-do-item-no-cofre>"
```

- Produto: SEI 4.0.12, sistema "HU BRASIL" (nome e versão aparecem no rodapé de qualquer
  instalação — confira ali antes de assumir comportamento de outra versão).
- **Acesso: pela internet, sem VPN.** O DNS público (`8.8.8.8`, `1.1.1.1`) resolve para
  IP público; dentro da rede o DNS interno resolve o mesmo nome para IP privado
  (split-DNS) — os dois caminhos funcionam. Se não abrir, o problema é proxy/DNS do
  local, não exigência de VPN.
- Login: formulário SIP padrão (`#frmLogin`), botão de acesso `#sbmAcessar`, **sem SSO**.
  Captcha não aparece no primeiro acesso; se aparecer, resolva no navegador e siga por CDP.
- `#selOrgao` **traz lista** (a Rede tem vários hospitais): sem `SEI_ORGAO` o login é
  recusado com a frase de senha inválida. Rode `sei_login.py tela` para listar as opções
  da sua instância em vez de deduzi-las.

## Unidades

O usuário costuma ter mais de uma unidade na mesma sessão, e a caixa é lida **por
unidade**. Acesso: `#lnkInfraUnidade` → "Unidades com Permissão".

| Conceito | Valor |
|---|---|
| Unidade de TI / divisão | `<SIGLA-UNIDADE-A>/<DIVISAO>/...` |
| Unidade de manutenção | `<SIGLA-UNIDADE-B>/...` |
| id em `chkInfraItem` | `<ID>` (leia na tela de troca; **não** deduza pelo nome) |

```bash
pip install -r requirements.txt && python -m playwright install chromium   # uma vez
python scripts/verificar.py                          # diz o que falta no ambiente

python scripts/sei_atribuidos.py                    # tudo atribuído ao usuário, todas as unidades
python scripts/sei_atribuidos.py --com-data         # opcional: inclui data da última modificação (mais lento)
python scripts/sei_unidades.py                      # lista as unidades (caixas) com permissão
python scripts/sei_caixa.py --unidade <SUBSTR>       # caixa de uma unidade (paginada)
python scripts/sei_caixa.py --usuario <login> --jsonl paginas.jsonl
python scripts/sei_login.py tela                     # diagnostica a tela de login (nao autentica)
```

Dependências: **Playwright** (obrigatória dos scripts desta skill, já no `requirements.txt`) e o
navegador `chromium` do próprio Playwright. Opcionais: `bw serve` para a credencial (senão
`SEI_USUARIO`/`SEI_SENHA`) e a skill `anonimizacao-lgpd`, **incluída neste repositório** — obrigatória antes de ler
processo com dado pessoal:

> **Sem Playwright instalado?** Não copie um transporte para cá: o catálogo genérico `sei-brasil`
> tem `sei_cdp.py`, que fala Chrome DevTools Protocol direto, em stdlib pura (não precisa de
> `playwright` nem de `websockets`) e reaproveita o navegador já aberto em
> `--remote-debugging-port`. Vale também quando a sessão é longa com muitas leituras pequenas —
> para uma varredura completa de unidades, o caminho Playwright mede menos tempo.
> Primeiro uso: `python sei_cdp.py orgaos` (lista `#selOrgao` por HTTP, sem navegador) e
> `python sei_cdp.py configurar` (pergunta URL e órgão uma vez e grava config local).
> Deixar uma cópia aqui criaria a terceira cópia da mesma mecânica — a canônica é a do catálogo.

```bash
python ../anonimizacao-lgpd/scripts/anonimizar.py documento.pdf --check   # exit 3 = tem PII
python ../anonimizacao-lgpd/scripts/anonimizar.py documento.pdf -o doc.anon.txt
```

Os dois scripts vêm dentro desta skill (veja `scripts/ORIGEM.md`) e são os mesmos do
catálogo genérico `sei-brasil`; a mecânica é documentada lá.

## Particularidades medidas no SEI 4.0.12

- Visão detalhada (`#tblProcessosDetalhado`): a contagem de colunas muda conforme a tela —
  medido nesta instalação: **14** na caixa da unidade e **11** na lista de atribuídos a mim.
  Sempre mapeie pelo texto do cabeçalho.
- `#lnkInfraUnidade` aparece **duplicado** no DOM (barra fixa + responsiva); o primeiro é
  invisível e trava `page.click`. Use o `onclick` do visível.
- O mesmo processo pode estar designado em **duas unidades** ao mesmo usuário. Conte
  designações e processos distintos separadamente.
- Unidade sem nada designado devolve **zero tabelas** e nenhum caption: é vazio, não erro.
- Ao editar documentos internos via CKEditor (`txaEditor_*`), o conteúdo usa entidades HTML (`&ccedil;`, `&atilde;`, `&mdash;`) — trate-as ao buscar/substituir texto.
- Marcadores são configurados por órgão e mudam com o tempo; trate a coluna como texto,
  filtre pelo que existir hoje. A coluna "Anotação" traz lembrete do usuário, não status.

## Regras locais

1. **Nunca assinar documento no SEI em nome do titular da conta** — nem "para adiantar". Corpo de ofício/e-mail termina em `"Atenciosamente,"`; despacho interno termina em `"À consideração superior."` (sem `"Local e data"`, sem cargo/SIAPE no texto).
2. Processo com dado pessoal (pessoa física, sindicato, ouvidoria, saúde): rodar
   `anonimizacao-lgpd` antes de qualquer leitura pelo LLM.
3. Número de processo **não** indica unidade de origem: leia no processo.
4. Falha de login com os campos conferidos pede regravação da credencial no cofre — não
   variação de preenchimento. Três tentativas é o limite prático.
5. **Nunca montar URL de ação à mão:** sem `infra_hash` válido a sessão cai ("Link sem assinatura"). Parta sempre dos links/funções da página atual.
6. **Nada sai sem ordem explícita:** envio de e-mail ou ação irreversível só após confirmação explícita do usuário. E-mails devem ser juntados impressos em PDF, nunca transcritos.
7. **Formato padrão ao listar processos atribuídos:**
   - Resumo em 1 linha: `Seus processos atribuídos no SEI (<Órgão>): X designações, Y processos distintos — <Unidade1> N, <Unidade2> M.`
   - Tabela Markdown: `| Processo | Unidade | Tipo / objeto | Marcador |`
   - Nota final: `A lista de atribuídos não traz dias parados — prazo só abrindo cada processo e lendo o histórico. Nada foi tramitado, é leitura.`

## Desempenho

`scripts/sei_atribuidos.py` leva ~31 s (3 unidades) com o padrão `SEI_ESPERA_FACTOR=0.3`;
`SEI_ESPERA_FACTOR=1.0` reproduz as pausas conservadoras originais (~84 s). Tabela de
medições, o que não funcionou e como remedir: `references/desempenho.md`.
