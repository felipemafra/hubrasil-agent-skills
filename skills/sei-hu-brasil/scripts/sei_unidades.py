#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lista as unidades (caixas) às quais o usuário logado tem permissão no SEI.

Abre a tela 'Unidades com Permissão' (`#lnkInfraUnidade`) e extrai os itens
sem percorrer processos, sem gastar tokens.

Uso:
    python sei_unidades.py           # lista legível
    python sei_unidades.py --json    # saída em JSON
    python sei_unidades.py --headed  # abre navegador visível

Ambiente: o mesmo de `sei_login.py` (SEI_URL, SEI_ORGAO, SEI_USUARIO/SEI_SENHA,
SEI_ITEM_HINT, BW_URL).

Só leitura: não tramita, não atribui, não assina nada.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sei_login as sl  # noqa: E402
from sei_atribuidos import unidades  # noqa: E402


def main(argv):
    if not os.environ.get("SEI_URL"):
        print("defina SEI_URL", file=sys.stderr)
        return 2

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser, page = sl.abrir_navegador(p, headless="--headed" not in argv)
        try:
            log = sl.logar(page, orgao=os.environ.get("SEI_ORGAO"))
            if not log.get("ok"):
                print(json.dumps({"login": log}, ensure_ascii=False, indent=1))
                return 3
            lista = unidades(page)
        finally:
            browser.close()

    if "--json" in argv:
        print(json.dumps({
            "unidade_atual": log.get("unidade"),
            "total": len(lista),
            "unidades": lista,
        }, ensure_ascii=False, indent=1))
        return 0

    print(f"{len(lista)} unidade(s) com permissão (atual: {log.get('unidade') or 'desconhecida'}):")
    for u in lista:
        print(f"  {u['titulo']} (id={u['valor']})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
