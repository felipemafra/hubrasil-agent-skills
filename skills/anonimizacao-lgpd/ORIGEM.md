# Origem desta skill

Cópia de `agent-skills/skills/anonimizacao-lgpd` (versão canônica lá).

Motivo da cópia: a skill `sei-hub-brasil` exige anonimização **antes** de qualquer leitura
de processo com dado pessoal — dependência que precisa estar no mesmo pacote para não
falhar na hora em que importa.

Ao corrigir: altere em `agent-skills`, depois recopie com
`cp -r agent-skills/skills/anonimizacao-lgpd skills/`.

Dependência opcional: `pdftotext` (poppler) para PDF. DOCX/XLSX/PPTX, HTML e TXT/MD
funcionam com a biblioteca padrão do Python.
