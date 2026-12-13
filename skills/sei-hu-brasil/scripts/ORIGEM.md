# Origem destes scripts

`sei_login.py`, `sei_caixa.py`, `sei_atribuidos.py` e `verificar.py` (e o `requirements.txt`) são **cópia** de
`agent-skills/skills/sei-brasil/scripts/` (catálogo genérico).

Por que a cópia: a skill precisa ser utilizável sozinha, sem depender de outra pasta do
lado. O custo é que a mecânica vive em dois lugares — a versão canônica é a do
`agent-skills`:

- corrija em `agent-skills` primeiro;
- recopie para cá com
  `cp agent-skills/skills/sei-brasil/{scripts/{sei_login,sei_caixa,sei_atribuidos,verificar}.py,requirements.txt} skills/sei-hub-brasil/`;
- confira com `sha256sum` nos dois lados (normalizando CRLF), que foi como a sincronia foi
  verificada na última publicação.

O que é da instalação (URL, órgão, unidades, marcadores) **não** está no código: entra por
variável de ambiente.
