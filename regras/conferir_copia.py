#!/usr/bin/env python3
"""Confere que a cópia derivada do peep-videos não foi editada à mão (AL-046).

Este arquivo é copiado, igual, para cada repositório derivado por scripts/propagar_regras.py,
junto com um FONTE.json na mesma pasta. O FONTE.json lista cada arquivo copiado (caminho a partir
da raiz do repositório) com o sha256 que ele tinha na fonte. Arquivo diferente ou faltando reprova.

O que isto não prova: que a cópia é a versão mais nova. Quem compara com a fonte é
scripts/propagar_regras.py conferir, no peep-videos.

Para mudar uma regra ou ferramenta copiada: mude no peep-videos por PR e copie de novo
(python3 scripts/propagar_regras.py copiar --raiz ..). Nunca edite a cópia.

Uso: python3 <pasta>/conferir_copia.py [--raiz <raiz-do-repo>]
Só biblioteca padrão.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent


def achar_raiz(partida: Path) -> Path:
    for p in (partida, *partida.parents):
        if (p / ".git").exists():
            return p
    return Path.cwd()


def sha256(f: Path) -> str:
    return hashlib.sha256(f.read_bytes()).hexdigest()


def conferir(fonte_json: Path, raiz: Path) -> list[str]:
    dados = json.loads(fonte_json.read_text(encoding="utf-8"))
    erros = [] if dados["arquivos"] else ["FONTE.json sem nenhum arquivo na lista"]
    for caminho, esperado in sorted(dados["arquivos"].items()):
        f = raiz / caminho
        if not f.is_file():
            erros.append(f"faltando: {caminho}")
        elif sha256(f) != esperado:
            erros.append(f"diferente da fonte: {caminho}")
    return erros


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--raiz", type=Path, help="raiz do repositório (padrão: sobe até achar .git)")
    a = ap.parse_args(argv)
    fonte_json = AQUI / "FONTE.json"
    if not fonte_json.is_file():
        print(f"FONTE.json não encontrado em {AQUI}")
        return 1
    raiz = (a.raiz or achar_raiz(AQUI)).resolve()
    dados = json.loads(fonte_json.read_text(encoding="utf-8"))
    erros = conferir(fonte_json, raiz)
    origem = f"{dados.get('fonte')} @ {dados.get('commit')} ({dados.get('data')})"
    if erros:
        print(f"cópia derivada REPROVADA ({len(erros)} de {len(dados['arquivos'])} arquivos), fonte {origem}:")
        for e in erros:
            print("  " + e)
        print("Mude no peep-videos por PR e rode lá: python3 scripts/propagar_regras.py copiar --raiz ..")
        return 1
    print(f"cópia derivada ok: {len(dados['arquivos'])} arquivos sem edição desde a cópia de {origem}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
