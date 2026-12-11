# AGENTS.md — leia isto antes de usar estas skills

Você foi apontado para este repositório para **consultar o SEI (Sistema Eletrônico de
Informações) de uma unidade da Rede Ebserh**, em modo somente leitura. Este arquivo é a
ordem de execução; o detalhe está em `skills/*/SKILL.md`.

## 1. Verifique o ambiente (não pule)

```bash
cd skills/sei-hub-brasil
pip install -r requirements.txt          # playwright
python -m playwright install chromium    # navegador controlado; ~150 MB
python scripts/verificar.py              # diz exatamente o que falta, item por item
```

`verificar.py` sai com código `1` enquanto faltar algo. Só continue quando sair `0`.

## 2. Configure (nada de valor real neste repositório)

```bash
export SEI_URL=https://<host-do-sei>     # ex.: https://sei.<dominio>.gov.br
export SEI_ORGAO="<sigla-do-orgao>"      # substring de uma opção do seletor de login
export SEI_ITEM_HINT="<termo-do-cofre>"  # opcional: item do Bitwarden
# OU, sem cofre:
export SEI_USUARIO=... SEI_SENHA=...     # nunca ecoe estes valores
```

Listar os órgãos disponíveis **sem** autenticar: `python scripts/sei_login.py tela`.

## 3. Consultar

```bash
python scripts/sei_login.py tela                       # diagnostica a tela de login
python scripts/sei_caixa.py                            # caixa da unidade atual
python scripts/sei_caixa.py --unidade <SUBSTR>          # troca de unidade antes
python scripts/sei_caixa.py --usuario <login> --json   # o que está atribuído a alguém
python scripts/sei_atribuidos.py                       # todas as unidades do usuário
```

Todas as saídas têm modo `--json`. Nada aqui escreve no SEI: o conjunto de scripts é
somente leitura (não assina, não tramita, não altera documento).

## 4. Antes de mandar conteúdo de processo para um LLM

Processo pode ter dado pessoal. Rode o gate:

```bash
python ../anonimizacao-lgpd/scripts/anonimizar.py documento.pdf --check   # exit 3 = tem PII
python ../anonimizacao-lgpd/scripts/anonimizar.py documento.pdf -o doc.anon.txt
```

Leia o `.anon.txt`, nunca o bruto. Documento classificado como sigiloso não entra no
contexto, nem anonimizado.

## 5. Regras que valem para qualquer agente

- Nunca assinar, tramitar ou concluir processo em nome do titular da conta.
- Nunca imprimir senha, token ou conteúdo de cofre na conversa ou em log.
- `infra_hash` do SEI é por sessão: sempre navegar por link/`onclick` da página atual, nunca
  montar URL à mão.
- Colunas de tabela são identificadas pelo **texto do cabeçalho** (a contagem muda entre
  telas e instalações).
- Falha de login com campos conferidos = credencial desatualizada, não variação de
  preenchimento.

## Compatibilidade

Os scripts usam apenas Python 3.9+ e Playwright; não dependem de ferramenta de agente
específica (Hermes, Claude Code, Codex, Antigravity, Cursor). O que muda entre agentes é só
como as skills são registradas: copie `skills/` para o diretório de skills do seu agente
(`~/.claude/skills`, `~/.codex/skills`, `~/.gemini/skills`, ou equivalente) ou aponte o
agente para este repositório e peça para ler este `AGENTS.md`.

**Máquina sem Playwright:** não instale nada nem copie script para cá. Use `sei_cdp.py` do
catálogo `agent-skills` (`skills/sei-brasil/scripts/`): fala CDP direto com um navegador já
aberto em `--remote-debugging-port`, em stdlib pura. Mesmas tarefas de leitura
(`estado`, `login`, `caixa`, `abrir`, `doc`, `js`), sem `playwright` e sem `websockets`.
