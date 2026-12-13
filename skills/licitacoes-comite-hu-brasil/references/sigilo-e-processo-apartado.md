# Sigilo, classificação e processo apartado — o que vale no HU Brasil

Três regimes diferentes costumam ser confundidos. Separe antes de responder qualquer coisa
sobre "processo sigiloso":

| Regime | Objeto | Base | Efeito no SEI |
|---|---|---|---|
| **Grau de sigilo** (classificação) | informação cujo sigilo é imprescindível à segurança da sociedade/Estado | LAI (Lei 12.527/2011, arts. 23-24); Decretos 7.724/2012 e 7.845/2012; **PCIST Ebserh** | **não tramita no SEI** — fica em suporte físico **apartado**, com TCI |
| **Sigilo legal / dados pessoais** | informação pessoal, dados de saúde, investigação, corregedoria | LGPD; LAI art. 31; normas de pessoal e correcional | processo SEI com nível de acesso **sigiloso** (credencial) |
| **Restrição do procedimento licitatório** | valor estimado e proposta até a fase de lances | Lei 13.303, art. 34; **RCC 3.0, art. 30** (e art. 265 para publicidade dos atos) | corre no processo normal; o conteúdo é que não se divulga |

Regra de ouro: **sigilo legal não é grau de sigilo**. O art. 30, § 2º, da PCIST diz que
informação cujo sigilo decorre de outra legislação, documento preparatório e dado pessoal
**não** recebem os graus reservado/secreto/ultrassecreto. Vão para processo SEI sigiloso,
não para o cofre físico apartado.

## PCIST — Política de Classificação de Informação, Sigilo e Temporalidade (Ebserh, 2021)

Texto integral conferido (PDF oficial, 50 artigos). O que importa:

- **Art. 14** — informação pessoal não é pública e tem acesso restrito por **até 100 anos** desde
  a produção, independentemente de classificação de sigilo.
- **Art. 22** — a classificação se formaliza em **TCI** (Termo de Classificação de Informação):
  grau, categoria (CIDIC), tipo de documento, razões, prazo ou evento, fundamento legal e
  autoridade classificadora. O TCI acompanha a informação. **O conteúdo do TCI é público,
  exceto o campo "razões para a classificação"**, que herda o grau da informação.
- **Art. 23** — cada HU mantém **rol de informações classificadas** (CIDIC, categoria, dispositivo
  legal, datas de produção e classificação, prazo). Só entram reservadas, secretas e ultrassecretas.
- **Art. 24** — documento/processo com graus diferentes recebe **o grau mais elevado**, garantido
  o acesso às partes não classificadas por **certidão, extrato ou cópia**.
- **Art. 25** — se a informação classificada **tiver de tramitar fora do SEI**, abre-se **processo
  sigiloso** com **despacho público** informando: interessado, data, assunto genérico, que a
  informação é classificada, a legislação específica e, se possível, o artigo da PCIST, o grau,
  o prazo de guarda, a destinação final e que tramitará **fisicamente fora do SEI**. Parágrafo
  único: se só **parte** do processo eletrônico tramitar fora, aplica-se o mesmo procedimento
  no próprio processo.
- **Art. 27** — o nível de acesso é o da competência da autoridade classificadora (art. 31).
  Quem não é credenciado só acessa excepcionalmente com **TCMS** (Termo de Compromisso de
  Manutenção de Sigilo, Anexo III), sob responsabilidade penal, civil e administrativa.
  **Todo colaborador da Rede — celetista, RJU, precarizado ou terceirizado — deve assinar TCMS.**
- **Art. 29** — graus: **ultrassecreto até 25 anos** (prorrogável uma vez), **secreto até 15 anos**,
  **reservado até 5 anos** (os dois últimos não prorrogáveis). **§ único: documentos reservados,
  secretos e ultrassecretos não tramitam no SEI! e devem ser removidos e destruídos se não for
  possível guarda segura.**
- **Art. 30** — classifica-se na geração ou depois; § 2º veda classificar nesses graus o que é
  sigiloso por outra lei, documento preparatório e informação pessoal.
- **Art. 31** — competência: ultrassecreto = PR/VP/Ministro de Estado; secreto = essas autoridades
  **+ Presidente da Ebserh**; reservado = as anteriores **+ Diretores, Chefe de Gabinete da
  Presidência e Superintendentes dos HUs**. § 1º: a área técnica que produziu a informação
  **indica** grau e temporalidade. § 2º: o Superintendente pode delegar.
- **Arts. 32-39** — desclassificação/reclassificação/repactuação de prazo por **reavaliação**
  (de ofício ou por provocação), formalizada em TCI; o novo prazo mantém a data de produção.
  Rol de desclassificadas com NUP, grau anterior etc.
- **Arts. 42-44** — **CPADS** assessora as autoridades do art. 29 e mantém a **LICI** (Lista de
  Intenção de Classificação de Informações) no sítio, a partir dos TCIs dos HUs.
- **Art. 28** — temporalidade segue a tabela do CONARQ (atividades-meio); a Ebserh edita a sua
  para atividades-fim.

## Regra do "apartado" — o que fica fora do SEI

Texto padrão do SEI (reproduzido nas cartilhas oficiais, p. ex. Memp e Funai):

> "Os documentos com informação classificada em grau de sigilo deverão ser formalizados e
> mantidos em suporte físico, **apartado do processo eletrônico correspondente**, e submetidos
> aos procedimentos dispostos nos Decretos nº 7.724, de 2012, e nº 7.845, de 2012."

Consequências operacionais:

1. O documento classificado **existe em papel**, em pasta/cofre próprio, e **não** é digitalizado
   no processo eletrônico.
2. O processo eletrônico correspondente **referencia** o apartado (o "despacho público" do art. 25
   da PCIST é o instrumento da Ebserh).
3. O **controle de tramitação do apartado físico** é feito por modelo de documento próprio, com
   qualificação e assinatura de quem envia e de quem recebe, **dentro do próprio apartado**.
4. Se o documento for **desclassificado**, o apartado físico é **digitalizado e capturado** no
   processo eletrônico correspondente.
5. Documento classificado **nunca** entra como anexo de processo de contratação, nem em pasta de
   rede, nem em e-mail; se não houver guarda segura, o destino é **remoção e destruição** (art. 29,
   § único, PCIST).

## Processo SEI com nível de acesso "sigiloso" (credencial)

Mecânica do sistema (idêntica em toda a Rede; POPs de outros órgãos servem de roteiro):

- Só é possível marcar "sigiloso" se o **tipo de processo** permitir; ao classificar um documento,
  **todo o processo** herda o nível mais restritivo.
- O processo sigiloso **não aparece** para os demais membros da unidade: só para o criador e para
  quem recebeu **credencial de acesso**.
- **Não se envia por "Enviar Processo" (tramitação)** — o envio é a **concessão de credencial**.
  Cada abertura pede a senha do sistema (camada extra; exige liberar pop-up).
- Quem recebe credencial **pode conceder** credencial a outros; o perfil **"acervo de sigilosos"**
  da unidade também concede.
- A credencial vale **na unidade em que foi concedida**. Acesso externo ao interessado só se ele
  estiver habilitado como usuário externo.
- O processo sigiloso **não aparece na Pesquisa Pública**.

Tipos de processo e hipótese legal são escolhidos no ato da abertura. Exemplo real da Rede
(POP.DGP.033, exames ocupacionais): tipo **"Pessoal: Gestão do Programa de Controle Médico e
Saúde Ocupacional (PCMSO)"**, especificação "Apuração de descumprimento de convocação de saúde
ocupacional", nível **sigiloso**, hipótese legal **"Investigação de Responsabilidade de Servidor
(art. 150 da Lei 8.112/1990)"**.

## Mapa dos POPs/normas que mandam usar processo sigiloso

| Documento | O que manda abrir sigiloso |
|---|---|
| **POP.DGP.001** (atestados e declarações de saúde) | atestado de doença infectocontagiosa (Anexo V) e declarações de comparecimento via **processo SEI sigiloso credenciado ao empregado da Usost**, com o "Formulário de Entrega de Declaração de Saúde" |
| **POP.DGP.033** (exames ocupacionais, v. 02/03) | abertura de processo sigiloso com dados de saúde do empregado movimentado (prontuário, atestados de 60 dias, dosimetria); apuração de descumprimento de convocação; credencial ao profissional da Usost de destino |
| **Norma Operacional de Controle Disciplinar (NOCD)** | art. 16, § único: comunicação de irregularidade à Ouvidoria **via processo eletrônico sigiloso**; art. 29: sigilo da IP; art. 52, XII: **credenciar o acusado no processo eletrônico sigiloso** e conceder acesso externo temporário ao advogado por procuração; art. 78, § único: incidente de sanidade mental em **auto apartado** apensado ao principal; arts. 109-110: sigilo da atividade correcional, vedada tramitação a terceiros |
| **POPs de HU** (ex.: HC-UFTM POP.UGQSP.002 evento adverso grave; POP de videomonitoramento; POP de alteração de dados bancários; POP de carta de anuência de pesquisa) | encaminhamentos com dado sensível, imagem, dado bancário ou projeto de pesquisa por **processo SEI sigiloso** |

Nenhum desses POPs se chama "processo sigiloso apartado": o **apartado** é o suporte físico do
documento classificado (regra do SEI/PCIST art. 25 e 29), e o **processo sigiloso** é o nível de
acesso com credencial. São coisas distintas — verifiquei no índice do portal e nas cartilhas.

## Quando o pedido é de licitação

- **Valor estimado sigiloso** (RCC art. 30, espelhando Lei 13.303, art. 34): sigilo até a fase de
  lances; divulga-se o detalhamento de quantitativos e o que a lei exige. Nunca revelar o estimado
  em pedido de cotação, despacho ou conversa.
- **Atos do processo de contratação são públicos** (RCC art. 265), ressalvadas as hipóteses de
  sigilo imprescindível à segurança da sociedade/Estado e as informações pessoais.
- Documento **classificado** em grau de sigilo **não** pode ser anexado ao processo de contratação:
  fica apartado em papel, e o processo referencia o apartado.
- Proposta e documentação de habilitação ficam sob sigilo até a abertura (regra do procedimento),
  sem virar "processo sigiloso" no SEI.
- Comissão de licitação: guardar sigilo é dever funcional; vazamento de estimado ou de proposta é
  infração, além de risco de anulação.

## Checklist rápido antes de responder/aconselhar

1. Que sigilo é? (grau de sigilo / sigilo legal-LGPD / restrição de licitação) — se não estiver claro,
   pergunte; a solução é diferente em cada caso.
2. É grau de sigilo? → TCI + autoridade competente do art. 31 + papel **apartado**; nunca no SEI.
3. É dado pessoal/saúde/correcional? → **processo SEI sigiloso** com credencial ao setor competente;
   despacho público quando houver parte eletrônica referenciando o que está fora.
4. Vai para terceiro não credenciado? → **TCMS** (art. 27, § 1º) e só excepcionalmente.
5. É licitação? → valor estimado sob sigilo até a fase de lances; o resto é público.
6. Não sei o tipo de processo/hipótese legal → consultar a Unidade de Gestão Documental/Arquivo
   do HU antes de abrir; tipo errado obriga a refazer.

## Fontes conferidas

- PCIST Ebserh (2021), íntegra em PDF no portal HU Brasil — `/hubrasil/pt-br/governanca/governanca-corporativa/politica-de-classificacao-de-informacao-sigilo-e-temporalidade/` (50 artigos, texto extraído e lido).
- Norma Operacional de Controle Disciplinar (Ebserh), cópia em PDF no portal HU Brasil (HC-UFTM) — íntegra lida.
- POP.DGP.001 v02 (Ato SEI nº 53/2024) e POP.DGP.033 v02/v03 (Ato SEI nº 82/2025; nº 263/2026) — páginas oficiais em `/hubrasil/pt-br/acesso-a-informacao/agentes-publicos/legislacao-e-normas-de-gestao-de-pessoas/saude-ocupacional/`.
- Cartilha do usuário SEI (Memp, out/2023) e Cartilha SEI – público interno (Funai): regra do apartado físico e níveis de acesso.
- POP SEI-UFF "Processos Sigilosos" (2024): mecânica de credencial, envio e Pesquisa Pública.

Limite declarado: os PDFs do portal HU Brasil estavam instáveis (HTTP 503) na coleta; os textos
acima vieram do PCIST e da NOCD íntegros, dos POPs por suas páginas oficiais e das cartilhas do
SEI. Se precisar citar artigo de POP.DGP específico, reconferir a página do documento.
