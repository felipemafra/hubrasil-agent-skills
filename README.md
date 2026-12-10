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

## Instruções para agentes

1. Importe primeiro `sei-brasil` (do catálogo genérico): é ele que tem login, `infra_hash`,
   iframes e extração.
2. Importe a skill de perfil e **preencha as variáveis de ambiente** listadas no
   `SKILL.md` com os valores da sua instalação.
3. Falta de valor real não é motivo para adivinhar: `sei_login.py tela` mostra a lista de
   órgãos e unidades disponíveis na sua instância.
