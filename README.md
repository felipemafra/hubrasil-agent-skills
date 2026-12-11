# hubrasil-agent-skills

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
| `licitacoes-comite-hub-brasil` | Comitê de licitações sob **Lei 13.303 + RCC 3.0**: rito E0→E7, papéis, as cinco superfícies de impugnação e o regime de sigilo (valor estimado, grau de sigilo, processo apartado, credencial no SEI). | [`skills/licitacoes-comite-hub-brasil`](skills/licitacoes-comite-hub-brasil) |
| `anonimizacao-lgpd` | Anonimização determinística de dados pessoais (PDF, DOCX, HTML, TXT) antes de mandar documento a LLM — **incluída** porque o SEI lida com processo de pessoa física. | [`skills/anonimizacao-lgpd`](skills/anonimizacao-lgpd) |

## Começar em 4 comandos

```bash
git clone https://github.com/felipemafra/hubrasil-agent-skills
cd hubrasil-agent-skills/skills/sei-hub-brasil
pip install -r requirements.txt && python -m playwright install chromium
python scripts/verificar.py            # lista o que falta (variáveis, cofre, rede)
```

Depois de `verificar.py` sair `0`: defina `SEI_URL` e `SEI_ORGAO` e rode
`python scripts/sei_caixa.py`. A ordem completa, escritas para outro agente seguir, está em
[`AGENTS.md`](AGENTS.md).

## Copia e cola para colegas da HU Brasil

Se você usa **Antigravity** (ou outro agente compatível com `SKILL.md`), copie e cole o bloco abaixo no terminal para instalar as skills localmente:

**Windows (PowerShell):**
```powershell
git clone https://github.com/felipemafra/hubrasil-agent-skills $env:TEMP\hubrasil-agent-skills
Copy-Item -Recurse -Force $env:TEMP\hubrasil-agent-skills\skills\* "$env:USERPROFILE\.gemini\config\skills\"
```

**Linux / macOS:**
```bash
git clone https://github.com/felipemafra/hubrasil-agent-skills /tmp/hubrasil-agent-skills
mkdir -p ~/.gemini/config/skills && cp -r /tmp/hubrasil-agent-skills/skills/* ~/.gemini/config/skills/
```

### Perguntas que você precisa responder (variáveis de ambiente)

Antes de rodar pela primeira vez, defina estas variáveis no seu ambiente (ou peça para o agente configurar para você):

1. **Qual é a URL do seu SEI?** (`SEI_URL`) — Ex.: `https://sei.<dominio>.gov.br`
2. **Qual é o seu órgão no seletor de login?** (`SEI_ORGAO`) — Substring exata que aparece em `#selOrgao` (se não souber, rode `python scripts/sei_login.py tela` para listar).
3. **Como você vai autenticar?**
   - **Com Bitwarden (`bw serve`):** informe `SEI_ITEM_HINT` (termo para localizar o item no cofre).
   - **Sem Bitwarden:** informe `SEI_USUARIO` e `SEI_SENHA` nas variáveis de ambiente da sessão.

## O que vem em cada skill

Cada skill é autossuficiente: `SKILL.md` + `scripts/` + `requirements.txt`. Nada de
depender de outra pasta ao lado.

| Dependência | Necessária para | Como obter |
|---|---|---|
| Playwright + chromium | todos os scripts de navegador | `pip install -r skills/sei-hub-brasil/requirements.txt && python -m playwright install chromium` |
| *(nenhuma)* — transporte CDP | alternativa aos scripts de navegador, quando não há Playwright ou a sessão é longa | `sei_cdp.py` do catálogo `agent-skills` → `skills/sei-brasil/scripts/`; roda em stdlib pura sobre um navegador já aberto em `--remote-debugging-port` |
| Bitwarden (`bw serve`) | credencial sem digitar senha | skill `bitwarden-vault` no catálogo `agent-skills`; alternativa: `SEI_USUARIO`/`SEI_SENHA` |
| `pdftotext` (poppler) | anonimizar **PDF** | opcional; DOCX/XLSX/PPTX/HTML/TXT usam só a stdlib |

## Skills copiadas de outro repositório

`sei-hub-brasil` e `anonimizacao-lgpd` trazem cópia dos scripts do catálogo
`agent-skills` (fonte canônica). Cada cópia tem um `ORIGEM.md`/`scripts/ORIGEM.md` dizendo
de onde veio e como ressincronizar: corrija lá, recopie para cá.

## Instruções para agentes

1. Importe primeiro `sei-brasil` (do catálogo genérico): é ele que tem login, `infra_hash`,
   iframes e extração.
2. Importe a skill de perfil e **preencha as variáveis de ambiente** listadas no
   `SKILL.md` com os valores da sua instalação.
3. Falta de valor real não é motivo para adivinhar: `sei_login.py tela` mostra a lista de
   órgãos e unidades disponíveis na sua instância.
