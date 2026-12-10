# hubbrasil-agent-skills

Skills de agente com o **perfil de instalação** das unidades da Rede Ebserh / HU Brasil,
complementares ao catálogo genérico [agent-skills](https://github.com/felipemafra/agent-skills).

Regra deste repositório: **mecânica genérica mora no `agent-skills`; aqui mora só o que é
da instalação** (URL, valor do órgão no seletor de login, unidades, marcadores internos,
fluxo de atribuição). Nada de credencial, nada de nome de pessoa, nada de dado de processo.

Os exemplos são **anonimizados por desenho**: os valores reais da sua unidade entram por
variável de ambiente ou no seu fork — nunca neste repositório público.

| Skill | Descrição | Caminho |
|---|---|---|
| `sei-hub-brasil` | Perfil de instalação do SEI 4.x (HU BRASIL): órgão, unidades, leitura de atribuídos e regras locais — como modelo para preencher com os dados da sua unidade. | [`skills/sei-hub-brasil`](skills/sei-hub-brasil) |

## O que vem em cada skill

Cada skill é autossuficiente: `SKILL.md` + `scripts/` + `requirements.txt`. Nada de
depender de outra pasta ao lado.

| Dependência | Necessária para | Como obter |
|---|---|---|
| Playwright + chromium | todos os scripts de navegador | `pip install -r skills/sei-hub-brasil/requirements.txt && python -m playwright install chromium` |
| Bitwarden (`bw serve`) | credencial sem digitar senha | skill `bitwarden-vault` no catálogo `agent-skills`; alternativa: `SEI_USUARIO`/`SEI_SENHA` |
| `anonimizacao-lgpd` | ler processo com dado pessoal | skill `anonimizacao-lgpd` no catálogo `agent-skills` (**não** incluída aqui) |

## Instruções para agentes

1. Importe primeiro `sei-brasil` (do catálogo genérico): é ele que tem login, `infra_hash`,
   iframes e extração.
2. Importe a skill de perfil e **preencha as variáveis de ambiente** listadas no
   `SKILL.md` com os valores da sua instalação.
3. Falta de valor real não é motivo para adivinhar: `sei_login.py tela` mostra a lista de
   órgãos e unidades disponíveis na sua instância.
