# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · leitura segura de entradas vindas da tela (ou de quem bater na porta): número que não é número vira erro de entrada (400), nunca erro 500.
Claude, 01/12/2026 (achado pela bancada de ataque)."""


def inteiro(v, rotulo="valor", padrao=None, minimo=None, maximo=None):
    if v is None or v == "":
        if padrao is not None:
            return padrao
        raise ValueError(f"{rotulo}: faltou o número.")
    if isinstance(v, bool) or not isinstance(v, (int, str, float)):
        raise ValueError(f"{rotulo}: precisa ser um número inteiro.")
    try:
        if isinstance(v, float):
            if v != int(v):
                raise ValueError
        n = int(v)
    except (ValueError, OverflowError):
        raise ValueError(f"{rotulo}: precisa ser um número inteiro.")
    if (minimo is not None and n < minimo) or (maximo is not None and n > maximo):
        raise ValueError(f"{rotulo}: fora do limite permitido.")
    return n


def real(v, rotulo="valor", padrao=0.0, minimo=None, maximo=None):
    if v is None or v == "":
        return padrao
    if isinstance(v, bool) or not isinstance(v, (int, float, str)):
        raise ValueError(f"{rotulo}: precisa ser um número.")
    try:
        x = float(v)
    except (ValueError, OverflowError):
        raise ValueError(f"{rotulo}: precisa ser um número.")
    if x != x or x in (float("inf"), float("-inf")):
        raise ValueError(f"{rotulo}: número inválido.")
    if (minimo is not None and x < minimo) or (maximo is not None and x > maximo):
        raise ValueError(f"{rotulo}: fora do limite permitido.")
    return x
