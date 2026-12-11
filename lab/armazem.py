# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · guardar arquivos JSON à prova de queda (grava em .tmp, força no disco, guarda o anterior como .bak e troca).
Escreve só dentro da pasta de dados do próprio Lab. Claude, 01/12/2026."""
import json
import os
import threading
import logging
import shutil
import tempfile

_TRAVA = threading.RLock()


def ler(caminho, padrao=None):
    caminho=os.fspath(caminho)
    for c in (caminho, caminho + ".bak"):
        try:
            with open(c, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            continue
    if os.path.exists(caminho) or os.path.exists(caminho + ".bak"):
        raise ValueError("Arquivo e backup ilegíveis: " + os.path.basename(caminho))
    return padrao


def _atomico(caminho, bruto):
    pasta=os.path.dirname(os.path.abspath(caminho))
    fd,tmp=tempfile.mkstemp(prefix='.lab-',suffix='.tmp',dir=pasta)
    try:
        with os.fdopen(fd,'wb') as f:
            f.write(bruto); f.flush(); os.fsync(f.fileno())
        os.replace(tmp,caminho)
        if os.name!='nt':
            try:
                dfd=os.open(pasta,os.O_RDONLY)
                try: os.fsync(dfd)
                finally: os.close(dfd)
            except OSError: pass
    finally:
        if os.path.exists(tmp): os.unlink(tmp)


def gravar(caminho, dados):
    caminho=os.fspath(caminho)
    bruto = json.dumps(dados, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode("utf-8")
    with _TRAVA:
        os.makedirs(os.path.dirname(os.path.abspath(caminho)), exist_ok=True)
        if os.path.exists(caminho):
            try:
                with open(caminho,'rb') as f: anterior=f.read()
                json.loads(anterior)
            except (OSError,ValueError): pass
            else: _atomico(caminho+'.bak',anterior)
        _atomico(caminho,bruto)
