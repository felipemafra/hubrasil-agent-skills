---
name: sei-hub-brasil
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
python scripts/sei_atribuidos.py          # todas as unidades de uma vez
python scripts/sei_login.py caixa         # caixa da unidade atual
python scripts/sei_login.py tela          # diagnostica a tela de login (nao autentica)
```

Os dois scripts vêm dentro desta skill (veja `scripts/ORIGEM.md`) e são os mesmos do
catálogo genérico `sei-brasil`; a mecânica é documentada lá.

## Particularidades medidas no SEI 4.0.12

- Visão detalhada (`#tblProcessosDetalhado`): **11 colunas** — em outras instalações há 14.
  Sempre mapeie pelo texto do cabeçalho.
- `#lnkInfraUnidade` aparece **duplicado** no DOM (barra fixa + responsiva); o primeiro é
  invisível e trava `page.click`. Use o `onclick` do visível.
- O mesmo processo pode estar designado em **duas unidades** ao mesmo usuário. Conte
  designações e processos distintos separadamente.
- Unidade sem nada designado devolve **zero tabelas** e nenhum caption: é vazio, não erro.
- Marcadores são configurados por órgão e mudam com o tempo; trate a coluna como texto,
  filtre pelo que existir hoje. A coluna "Anotação" traz lembrete do usuário, não status.

## Regras locais

1. **Nunca assinar documento no SEI em nome do titular da conta** — nem "para adiantar".
2. Processo com dado pessoal (pessoa física, sindicato, ouvidoria, saúde): rodar
   `anonimizacao-lgpd` antes de qualquer leitura pelo LLM.
3. Número de processo **não** indica unidade de origem: leia no processo.
4. Falha de login com os campos conferidos pede regravação da credencial no cofre — não
   variação de preenchimento. Três tentativas é o limite prático.
