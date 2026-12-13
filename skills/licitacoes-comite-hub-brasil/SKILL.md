---
name: licitacoes-comite-hub-brasil
description: "Comitê de licitações da HU Brasil: RCC 3.0 na prática."
version: 1.1.0
license: MIT
platforms: [windows, linux, macos]
tags: [licitacao, rcc, lei-13303, comite, ebserh, sigilo]
---

# Comitê de licitações da HU Brasil — Lei 13.303 + RCC 3.0

Perfil de instalação do comitê de licitações da Rede Ebserh / HU Brasil. A mecânica genérica de
auditoria de documento público fica no catálogo [agent-skills](https://github.com/felipemafra/agent-skills);
aqui está o que é da instalação: o **rito do comitê**, as **normas internas** que se somam ao RCC
e o **regime de sigilo** que vale nesta casa.

## When to Use

Quando o pedido envolver analisar, auditar, impugnar, sustentar ou decidir sobre **processo de
contratação da Rede Ebserh** — ETP, pesquisa de preços, TR, edital, proposta, contrato — ou quando
alguém pedir "passa pelo comitê", "blinda o texto", "esse documento pode seguir?".

Não é para: compra fora do RCC (fundação de apoio, suprimento de fundos, diárias), nem para dar
parecer jurídico — quem dá é a Conjur.

## 1. Âmbito normativo — a ordem manda

| Nível | Norma | O que resolve |
|---|---|---|
| 1 | **Lei 13.303/2016** | estatuto das estatais: licitação, contratos, governança |
| 2 | **RCC 3.0** (Regulamento de Compras e Contratos da Ebserh, Resolução nº 297/2025) | procedimento interno: fases, peças, prazos, alçadas (art. 286 fixa a incidência) |
| 3 | **Normas operacionais** (ex.: NO de pesquisa de preços) | detalham um artigo do RCC |
| 4 | **POPs das unidades** | como o setor executa |

Regras de leitura:

- **Lei 14.133/2021 não se aplica diretamente** às estatais (Leis 8.666/93 e 10.520/02 foram revogadas); o que se invoca é **Lei 13.303/2016 + RCC 3.0**.
- POP nunca derroga RCC; norma operacional não pode restringir o que o RCC faculta.
- Citar dispositivo **conferido na fonte publicada**, nunca de memória — número de artigo errado
  derruba a peça inteira na mesa de controle. Use `references/rcc-indice-artigos.md` para localizar
  o artigo; se o número não bater com o assunto, o número está errado.
- Antes de dizer "o RCC exige", diga qual artigo; antes de dizer "a norma interna manda", diga qual
  documento, versão e ato que o aprovou.

## 2. Papéis — quem faz o quê

| Papel | Faz | Não faz |
|---|---|---|
| Demandante / unidade técnica | DFD, ETP, TR, orçamento, justificativa | não decide legalidade |
| **Comitê** (lentes: conformidade, sustentação normativa, impugnação, regime de sigilo) | audita, aponta risco, propõe redação | **não decide por quem tem alçada, não assina, não grava nada em processo** |
| Autoridade competente | decide, assina, assume o risco | não delega a decisão ao comitê |
| Conjur | análise jurídica (quando exigível) | não substitui a decisão técnica |
| Controle (auditoria, TCU, CGU) | questiona depois | — |

Decisão do gestor **formalizada em ato motivado com base declarada** não se reabre: o comitê registra
ressalva de escopo e atribui o risco a quem decidiu. Divergência não resolvida vai para ressalva,
não para veredito.

**Designação do colegiado:** sem ato de designação (portaria/norma) com data e vigência dentro do
processo, a tese de incompetência do colegiado é gratuita para o impugnante. Confira no início e
registre na pauta.

## 3. O rito — E0 a E7, com E2.5

Cada estação produz **um produto nomeado**; estação sem produto não aconteceu. Produto sem
**fonte + norma + trecho literal localizável** não entra.

| Estação | O que faz | Produto |
|---|---|---|
| **E0 — Pauta** | normaliza o pedido: documento e versão, o que se pede, entregável, prazo, decisões do gestor que não se reabrem, fontes verificáveis, **regime de sigilo do caso**, **ato de designação do colegiado** | pauta preenchida |
| **E1 — Inventário de exigências** | extrai cada exigência e localiza onde ela vive (DFD/ETP/projeto/TR/edital) e onde **não pode** aparecer | tabela exigência × nível × norma × necessidade |
| **E2 — Ataque** | lentes adversárias sobre as seis superfícies de impugnação | achados com severidade (bloqueante / grave / moderada / cosmética) |
| **E2.5 — Regime de sigilo** | classifica o caso em **um** dos três regimes (valor estimado / grau de sigilo / sigilo legal-dado pessoal), confere quem tem credencial e o que não sai da unidade | declaração de regime de sigilo: o que é público, o que fica apartado, quem acessa |
| **E3 — Sustentação** | cada ataque recebe resposta escrita e motivação com dispositivo | nota de motivação por requisito |
| **E4 — Exequibilidade** | atende à finalidade? cria ponto único de falha? a equipe opera e fiscaliza? prazo executável? | declaração de exequibilidade |
| **E5 — Redação** | documento próprio: texto pronto para colar. Documento de terceiro: pedido de correção (item, defeito, dispositivo, prazo) | texto substitutivo **ou** pedido de correção |
| **E6 — Gate** | dois portões objetivos + conferência mecânica de números e remissões | checklist + saída das varreduras |
| **E7 — Síntese** | briefing de decisão; gravação em documento só por ordem explícita do gestor | nota de decisão / parecer / e-mail |

**Gate E6 — dois portões, ambos bloqueantes:**

1. **Zero bloqueante e zero grave aberto** na tabela de achados.
2. **Varredura de sigilo no artefato** antes de sair da unidade: valor estimado não aparece em texto,
   planilha, nome de arquivo, metadado de PDF ou comentário; nenhum documento com grau de sigilo
   anexado ao processo eletrônico (PCIST art. 29, § único — fica em papel, apartado); nenhum dado
   pessoal fora de processo sigiloso com credencial. Peça que vai a LLM passa antes pelo anonimizador.

Portão fechado é achado **bloqueante**, mesmo que o resto do documento esteja impecável.

Falta de objeto, versão identificada, entregável ou prazo → **devolve o pedido** em E0. Falta de
fonte é **lacuna declarada**, não achado. Sem chancela em 7 voltas ou na 3ª reentrada, sai
**relatório de inconformidade** — vale mais que parecer forçado.

**Chancela** exige quatro votos — conformidade, sustentação, impugnação e **regime de sigilo** — e
os dois portões do E6 fechados.

## 4. As seis superfícies que impugnação e controle atacam

| Superfície | Forma do ataque | Dispositivo |
|---|---|---|
| Restrição à competitividade | marca, atestado incompatível, amostra desproporcional, prazo exíguo, certificação sem lei | RCC art. 49 (impugnação até 5 dias úteis antes), art. 122 (marca só motivada), art. 48 (prazos mínimos) |
| Motivação ausente | requisito sem necessidade demonstrada, quantitativo sem memória, solução sem alternativa | RCC arts. 25-26 (ETP), art. 32 (TR) |
| Preço | sobrepreço, inexequibilidade, cesta de preços frágil, BDI arbitrado | RCC arts. 28-29; arts. 128, 132-133 |
| Documento errado / nível errado | qualificação ou requisito de segurança descendo para o projeto; exigência de TR no ETP | RCC arts. 12-18, 20-27, 30-36 |
| Impedimento e vínculo | autor do projeto disputa; contato com fabricante = participação indireta | RCC art. 137 e §§ 2º-3º; art. 45, § 2º, III |
| **Vazamento de sigilo** | estimado em planilha, anexo ou metadado; custo unitário em minuta que circula; print de orçamento em conversa; documento classificado anexado ao processo eletrônico; processo sigiloso tramitado por envio | RCC art. 30; art. 265; PCIST arts. 25, 29 e 30, § 2º; LAI art. 31 |

A do **vínculo** é a mais subestimada: vínculo técnico ou comercial entre autor do projeto e
licitante é participação **indireta** — derruba o certame inteiro, não um item. A do **vazamento**
é a que parece menor: estimado divulgado antes dos lances anula o procedimento depois de publicado,
e anexar documento classificado é infração do art. 29, § único, da PCIST, não descuido de arquivo.

## 5. Sigilo — três regimes que não se confundem

Detalhe em [`references/sigilo-e-processo-apartado.md`](references/sigilo-e-processo-apartado.md).
Resumo operacional:

- **Valor estimado é sigiloso** até a fase de lances (RCC art. 30, espelhando Lei 13.303, art. 34);
  divulga-se quantitativo e o que a lei exige. Nunca repetir o estimado em pedido de cotação,
  despacho ou conversa.
- **Atos do processo são públicos** (RCC art. 265), salvo sigilo imprescindível à segurança da
  sociedade/Estado e dado pessoal.
- **Grau de sigilo (reservado/secreto/ultrassecreto)** segue a PCIST da Ebserh: TCI, autoridade
  competente e **documento em papel apartado do processo eletrônico** — não tramita no SEI.
- **Dado pessoal, de saúde ou correcional** não é grau de sigilo: vai para **processo SEI sigiloso**
  com credencial, e o envio se faz por concessão de credencial, não por tramitação.
- Terceiro não credenciado só acessa com **TCMS**, em caráter excepcional.

## 6. Forma de resposta

Português do Brasil, norma culta, direto. Primeiro o que **impede** a contratação (nulidade,
sobrepreço, desabastecimento), depois o que melhora. Todo achado com dispositivo e redação pronta.
Sem elogio, sem paráfrase do documento.

- Máximo de 3 linhas em conversa; detalhe em tabela quando o pedido for parecer.
- Nunca em primeira pessoa do singular em peça que sai da unidade; nada de "me parece".
- **Não assinar, não homologar, não gravar em SEI/Drive/e-mail sem ordem explícita.**
- Sem fonte, a afirmação vira "a verificar" — não vira achado.

## 7. Checklist mínimo antes de liberar documento

| Verificação | Base |
|---|---|
| Peças do art. 20 presentes | RCC art. 20 |
| ETP com os incisos do art. 26 | RCC art. 26 |
| Pesquisa de preços (art. 28; art. 29 com DEMO; art. 128 em engenharia) | RCC |
| TR conforme art. 32 e aprovação do art. 33 (+ validação de TIC quando for o caso) | RCC |
| Mapa de riscos (arts. 34-36) | RCC |
| Habilitação e competitividade (arts. 65 e ss.) | RCC |
| Análise jurídica: exigível ou dispensada (arts. 42, IV e 43) | RCC |
| Alçada da autoridade (arts. 275-277) | RCC |
| Ato de designação do colegiado no processo, com vigência | RCC (competência) |
| Regime de sigilo declarado em E2.5, sem vazamento em anexo, planilha, metadado ou nome de arquivo | RCC art. 30; PCIST art. 25 |
| Valor estimado sob sigilo, sem vazamento em anexo ou metadado | RCC art. 30 |
| Nenhum documento classificado anexado ao processo eletrônico | PCIST art. 29, § único |
| Varredura de PII/sigilo feita no artefato antes de sair da unidade | LAI art. 31; LGPD |

## 8. Uso fora do agente

Quem analisa em chat web ou em outra ferramenta usa
[`references/prompt-de-bolso.md`](references/prompt-de-bolso.md): a mesma dinâmica em um bloco
copiável — rito E0→E7, seis superfícies, E2.5, gate duplo e relatório de inconformidade. É derivado
desta skill e muda no mesmo commit quando o rito mudar.

## Dependências

Nenhuma. Skill documental: `SKILL.md` + `references/`.
