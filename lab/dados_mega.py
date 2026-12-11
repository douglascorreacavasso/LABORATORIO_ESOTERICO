# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · resultados reais da Mega-Sena (só leitura da fonte; o Lab guarda cópia própria com sha256). Claude, 01/12/2026.

Fonte: o MCR já tem os sorteios limpos (E:\\PROJETOS\\MCR - padro de dados massivos\\MEGA_REAL\\entradas\\real\\sorteios.csv, 1 a 3089 em 01/12).
O Lab NUNCA escreve na pasta do MCR nem na da Mega: copia o arquivo para DADOS\\mega_resultados.csv e escreve ao lado a origem e o sha256.
Resultados novos que ainda não estão na fonte entram à mão (resultados_extra.json), depois de conferidos."""
import csv
import datetime
import hashlib
import json
import os
from . import armazem

FONTE_PADRAO = os.environ.get("LAB_MEGA_CSV") or os.path.join(os.path.dirname(os.path.dirname(__file__)), "DADOS", "mega_resultados.csv")


def sha256_arquivo(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def _validar(linhas):
    """cada concurso tem 6 dezenas distintas de 1 a 60, em ordem, e os concursos vêm em sequência sem buraco."""
    if not linhas: raise ValueError("Base de resultados vazia")
    ant = None
    for c, d in linhas:
        if len(d) != 6 or len(set(d)) != 6 or any(not 1 <= x <= 60 for x in d) or d != sorted(d):
            raise ValueError(f"concurso {c}: dezenas inválidas {d}")
        if ant is not None and c != ant + 1:
            raise ValueError(f"buraco na sequência: {ant} -> {c}")
        ant = c
    return linhas


def ler_csv(caminho):
    with open(caminho, "r", encoding="utf-8", newline="") as f:
        linhas = list(csv.reader(f, delimiter=";"))[1:]
    return _validar([(int(l[0]), [int(x) for x in l[1:7]]) for l in linhas if l])


ROTULO_ORIGEM = "base de resultados da Mega-Sena"


def copiar_fonte(pasta_dados, fonte=None, forcar=False):
    """copia a fonte (leitura) para DADOS\\mega_resultados.csv. Só recopia se o sha256 da fonte mudou (ou se forçado)."""
    explicita = fonte or os.environ.get("LAB_MEGA_CSV")
    fonte = explicita or FONTE_PADRAO
    os.makedirs(pasta_dados, exist_ok=True)
    destino = os.path.join(pasta_dados, "mega_resultados.csv")
    meta_arq = os.path.join(pasta_dados, "mega_resultados.origem.json")
    if (not explicita and os.path.isfile(destino)) or not os.path.isfile(fonte):
        linhas = ler_csv(destino)
        if not linhas: raise ValueError("Base local vazia")
        sha = sha256_arquivo(destino)
        return {"origem": ROTULO_ORIGEM, "sha256": sha, "total": len(linhas), "primeiro": linhas[0][0], "ultimo": linhas[-1][0], "nota": "cópia local validada; fonte externa indisponível"}
    if os.path.abspath(fonte) == os.path.abspath(destino):
        return copiar_fonte(pasta_dados, fonte=destino + '.inexistente')
    sha = sha256_arquivo(fonte)
    meta = {}
    if os.path.exists(meta_arq):
        try:
            with open(meta_arq, "r", encoding="utf-8") as f:
                meta = json.load(f)
        except Exception:
            meta = {}
    if not forcar and meta.get("sha256") == sha and os.path.exists(destino) and sha256_arquivo(destino) == sha:
        if meta.get("origem") != ROTULO_ORIGEM:                 # 06/12: nada que diga de que pasta do disco veio (vai para o GitHub)
            meta["origem"] = ROTULO_ORIGEM
            with open(meta_arq, "w", encoding="utf-8") as f:
                json.dump(meta, f, ensure_ascii=False, indent=1)
        return meta
    linhas = ler_csv(fonte)                       # valida antes de copiar
    if not linhas: raise ValueError("Fonte vazia")
    tmp = destino + ".tmp"
    with open(fonte, "rb") as a, open(tmp, "wb") as b:
        b.write(a.read())
    os.replace(tmp, destino)
    meta = {"origem": ROTULO_ORIGEM, "sha256": sha, "total": len(linhas), "primeiro": linhas[0][0], "ultimo": linhas[-1][0],
            "copiado_em": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "nota": "cópia de leitura feita pelo Laboratório Esotérico; a fonte não é alterada"}
    with open(meta_arq, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    return meta


class Resultados:
    """todos os concursos conhecidos (cópia do MCR + os colados à mão), em memória (3.089 linhas ocupam poucos KB)."""

    def __init__(self, pasta_dados):
        self.pasta = pasta_dados
        self.recarregar()

    def recarregar(self):
        arq = os.path.join(self.pasta, "mega_resultados.csv")
        if not os.path.exists(arq):
            raise FileNotFoundError("Faltou DADOS\\mega_resultados.csv: rode copiar_fonte primeiro")
        base = ler_csv(arq)
        extra_arq = os.path.join(self.pasta, "resultados_extra.json")
        extra = [(int(x["concurso"]), [int(d) for d in x["dezenas"]]) for x in armazem.ler(extra_arq, {"resultados": []}).get("resultados", [])]
        ultimo = base[-1][0]
        for c, d in sorted(extra):
            if c == ultimo + 1:
                base.append((c, sorted(d)))
                ultimo = c
        self.lista = _validar(base)
        self.por_concurso = {c: d for c, d in self.lista}

    @property
    def ultimo(self):
        return self.lista[-1][0]

    def dezenas(self, concurso):
        return self.por_concurso.get(int(concurso))

    def anteriores(self, concurso, n=10):
        """os n jogos imediatamente ANTERIORES ao concurso (nunca ele, nunca os posteriores), do mais recente para o mais antigo."""
        c = int(concurso)
        if c not in self.por_concurso:
            return []
        i = c - self.lista[0][0]
        ini = max(0, i - n)
        return [{"concurso": cc, "dezenas": d} for cc, d in reversed(self.lista[ini:i])]

    def historico_ate(self, concurso):
        """lista de jogos com concurso < `concurso` (para ordens por frequência e por atraso sem espiar o futuro)."""
        c = int(concurso)
        return [(cc, d) for cc, d in self.lista if cc < c]

    def adicionar_resultado(self, concurso, dezenas):
        """resultado novo colado à mão: só aceita o próximo concurso da sequência."""
        concurso = int(concurso)
        d = sorted(int(x) for x in dezenas)
        _validar([(concurso, d)])
        if concurso != self.ultimo + 1:
            raise ValueError(f"O próximo concurso esperado é {self.ultimo + 1}.")
        extra_arq = os.path.join(self.pasta, "resultados_extra.json")
        extra = []
        if os.path.exists(extra_arq):
            with open(extra_arq, "r", encoding="utf-8") as f:
                extra = json.load(f).get("resultados", [])
        extra.append({"concurso": concurso, "dezenas": d, "colado_em": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")})
        armazem.gravar(extra_arq, {"resultados": extra})
        self.recarregar()
        return concurso
