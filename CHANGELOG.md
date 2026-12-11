# Changelog

Todas as alterações notáveis deste repositório serão documentadas neste arquivo.

## [2026-12-10]

### Adicionado
- `README.md` e `skills/sei-hub-brasil/SKILL.md`: referência ao transporte **CDP** (`sei_cdp.py` do
  catálogo `agent-skills`, `skills/sei-brasil/scripts/`) para quem não tem Playwright instalado ou
  opera sessão longa com muitas leituras pequenas. Sem cópia local, de propósito: mecânica genérica
  fica no catálogo.
- `skills/sei-hub-brasil/scripts/sei_unidades.py`: novo script para listar/inspecionar unidades disponíveis no SEI.
- `skills/sei-hub-brasil/SKILL.md`: regras operacionais locais (encerramento padrão, `infra_hash`, confirmação explícita antes de envios, e-mails em PDF e formato padrão de resposta).
- `README.md`: seção "Copia e cola para colegas da HU Brasil" com comandos de instalação e perguntas de configuração (`SEI_URL`, `SEI_ORGAO`, `SEI_ITEM_HINT` / `SEI_USUARIO` e `SEI_SENHA`).

### Alterado
- `skills/sei-hub-brasil/scripts/sei_atribuidos.py`: melhorias e ajustes na listagem de processos atribuídos.
