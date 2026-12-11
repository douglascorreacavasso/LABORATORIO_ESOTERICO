# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · ponte SÓ DE LEITURA com a numerologia do ASTRAL (item 28): astral\\tradicoes.py, função numerologia(nome, data, hoje, particulas). Claude, 01/12/2026.
O plano do Lab manda reaproveitar a numerologia do português que o ASTRAL já tem (acentos, ç, partículas, Y consoante, números mestres), não refazê-la.
O Lab IMPORTA a função (sem copiar código, sem escrever na pasta do ASTRAL nem bytecode) e confere o contrato: nome e ordem dos parâmetros, e a tabela de letras igual à do Lab.
A data de nascimento digitada pela pessoa NÃO é guardada em lugar nenhum (nem arquivo, nem grafo, nem registro)."""
import datetime
import importlib
import inspect
import os
import sys

ASTRAL_DIR = os.environ.get("LAB_ASTRAL_DIR") or r"E:\PROJETOS\ASTRAL\PROGRAMA_V1"
_MOD = None
_ERRO = ""


def carregar():
    global _MOD, _ERRO
    if _MOD is not None:
        return _MOD
    antes_flag, antes_path = sys.dont_write_bytecode, list(sys.path)
    try:
        sys.dont_write_bytecode = True
        if ASTRAL_DIR not in sys.path:
            sys.path.insert(0, ASTRAL_DIR)
        _MOD = importlib.import_module("astral.tradicoes")
        _ERRO = ""
    except Exception as e:
        _MOD, _ERRO = None, f"{type(e).__name__}: {e}"
    finally:
        sys.dont_write_bytecode = antes_flag
        if ASTRAL_DIR in sys.path and ASTRAL_DIR not in antes_path:
            sys.path.remove(ASTRAL_DIR)
    if _MOD is None:
        from . import numerologia_local
        _MOD = numerologia_local

    return _MOD


def verificar():
    """lista de problemas do contrato (vazia = tudo certo)."""
    from . import contas as C
    m = carregar()
    if m is None:
        return ["não consegui importar a numerologia do ASTRAL: " + _ERRO]
    prob = []
    f = getattr(m, "numerologia", None)
    if f is None:
        return ["falta a função numerologia"]
    if list(inspect.signature(f).parameters) != ["nome", "data", "hoje", "particulas"]:
        prob.append("parâmetros de numerologia mudaram: " + str(list(inspect.signature(f).parameters)))
    letras = getattr(m, "LETRAS", None)
    if letras != C.PITAGORICA:
        prob.append("a tabela de letras do ASTRAL difere da do Lab")
    try:
        r = f("Ana", "2000-01-31", datetime.date(2026, 12, 1), True)
        if r["total"] != 7 or r["caminho_de_vida"]["valor"] != 7:
            prob.append("resultado de conferência diferente do esperado (Ana, 31/01/2000)")
    except Exception as e:
        prob.append(f"numerologia falhou na conferência: {e!r}")
    return prob


def erro():
    return _ERRO


def _checar_data(txt):
    try:
        return datetime.date.fromisoformat(str(txt))
    except ValueError:
        raise ValueError("Data no formato AAAA-MM-DD.")


def numerologia(nome, nascimento, hoje=None, particulas=True):
    m = carregar()
    if m is None:
        raise RuntimeError("A numerologia do ASTRAL não carregou: " + _ERRO)
    nasc = _checar_data(nascimento)
    h = _checar_data(hoje) if hoje else datetime.date.today()
    if not (1900 <= nasc.year <= h.year):
        raise ValueError("Nascimento fora do intervalo razoável.")
    if not any(c.isalpha() for c in str(nome)):
        raise ValueError("Escreva o nome completo de registro (letras).")
    return m.numerologia(str(nome)[:200], nasc.isoformat(), h, bool(particulas))


def pessoal(nascimento, data):
    """ano, mês e dia pessoais (numerologia do ASTRAL) que uma data de nascimento dá para uma data qualquer; o nome não entra nessas três contas."""
    r = numerologia("x", nascimento, data)
    return {"ano": r["ano_pessoal"]["valor"], "mes": r["mes_pessoal"]["valor"], "dia": r["dia_pessoal"]["valor"]}
