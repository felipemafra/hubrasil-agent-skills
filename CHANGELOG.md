# Changelog

Todas as alterações notáveis deste repositório serão documentadas neste arquivo.

## [2026-12-11]

### Adicionado
- `skills/licitacoes-comite-hub-brasil/references/prompt-de-bolso.md`: a dinâmica em um bloco
  copiável, para análise em chat web ou por colega sem o agente — substitui o uso de documento
  avulso como prompt.
- `skills/licitacoes-comite-hub-brasil/`: nova skill com o **rito do comitê de licitações** da Rede
  Ebserh ancorado em Lei 13.303 + RCC 3.0 — âmbito normativo, papéis, estações E0→E7 com gate E6,
  as cinco superfícies de impugnação, checklist do art. 20 ao art. 277 e as proibições de atuação
  (não decide por alçada, não assina, não grava em processo sem ordem).
- `skills/licitacoes-comite-hub-brasil/references/rcc-indice-artigos.md`: índice do RCC 3.0 artigo a
  artigo (1 a 287, sem lacuna) para localizar dispositivo sem citar de memória.

### Alterado
- `skills/licitacoes-comite-hub-brasil/SKILL.md` **v1.1**: sigilo vira estação própria (**E2.5**),
  sexta superfície de ataque (**vazamento de sigilo**), pauta com regime de sigilo e ato de
  designação do colegiado, **gate E6 com dois portões objetivos** (zero bloqueante/grave + varredura
  de sigilo no artefato), chancela passa a exigir **quatro votos**, checklist com PCIST art. 29 e
  varredura de PII.

- `skills/licitacoes-comite-hub-brasil/references/sigilo-e-processo-apartado.md`: os três regimes de
  sigilo (grau de sigilo × sigilo legal × valor estimado), PCIST/Ebserh artigo a artigo, regra do
  documento **apartado em papel**, mecânica de credencial do processo sigiloso no SEI, mapa dos POPs
  que mandam abrir processo sigiloso e o gancho de licitação (RCC arts. 30 e 265).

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
