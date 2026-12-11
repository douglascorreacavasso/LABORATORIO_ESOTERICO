# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · ponte SÓ DE LEITURA com o motor de treino do Tarô (pasta do Tarô, taro/treino.py).
O Lab IMPORTA as funções puras (impressão sha256, faixa do acaso, tipos zener e dado, bloco selado); não copia código e não escreve na
pasta do Tarô (nem arquivos de bytecode). Se o contrato mudar (nome, assinatura, acaso), `verificar()` diz o que quebrou e o Lab segue
sem Zener e dado, em vez de errar calado. Claude, 01/12/2026."""
import importlib
import inspect
import os
import sys

TARO_DIR = os.environ.get("LAB_TARO_DIR") or r"E:\PROJETOS\TAROT\PROGRAMA_V1"

ASSINATURAS = {   # contrato esperado do motor v1.0 (conferido em 01/12/2026)
    "impressao": ["bloco_id", "n", "alvo", "sal"],
    "nota_pelo_acaso": ["acertou", "acaso"],
    "novo_bloco": ["perfil", "tipo", "tamanho", "cansaco_antes", "hipotese"],
    "vista_bloco": ["b"],
    "selar_palpite": ["b", "n", "palpite", "confianca", "nota", "tempo_s", "pausas_s", "cartas"],
    "fechar_bloco": ["b", "cansaco_fim", "incompleto"],
    "resultado_bloco": ["b"],
}
ACASO_ESPERADO = {"zener": 1 / 5, "dado": 1 / 6}
_TR = None
_ERRO = ""


def carregar():
    """importa taro.treino sem escrever nada na pasta do Tarô. Devolve o módulo ou None."""
    global _TR, _ERRO
    if _TR is not None:
        return _TR
    antes_flag, antes_path = sys.dont_write_bytecode, list(sys.path)
    try:
        sys.dont_write_bytecode = True
        if TARO_DIR not in sys.path:
            sys.path.insert(0, TARO_DIR)
        _TR = importlib.import_module("taro.treino")
        _ERRO = ""
    except Exception as e:
        _TR, _ERRO = None, f"{type(e).__name__}: {e}"
    finally:
        sys.dont_write_bytecode = antes_flag
        if TARO_DIR in sys.path and TARO_DIR not in antes_path:
            sys.path.remove(TARO_DIR)
    if _TR is None:
        from . import treino_local
        _TR = treino_local

    return _TR


def verificar():
    """lista de problemas do contrato (vazia = tudo certo)."""
    tr = carregar()
    if tr is None:
        return ["não consegui importar o motor do Tarô: " + _ERRO]
    problemas = []
    for nome, params in ASSINATURAS.items():
        f = getattr(tr, nome, None)
        if f is None:
            problemas.append(f"falta a função {nome}")
            continue
        real = list(inspect.signature(f).parameters)
        if real != params:
            problemas.append(f"{nome}: parâmetros {real} em vez de {params}")
    for tipo, acaso in ACASO_ESPERADO.items():
        t = getattr(tr, "TIPOS", {}).get(tipo)
        if not t or abs(t["acaso"] - acaso) > 1e-12:
            problemas.append(f"tipo {tipo}: acaso diferente do esperado")
    return problemas


def erro():
    return _ERRO
