# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · conferência INDEPENDENTE pelo núcleo de acaso do MCR (mcr_nucleo.py, só leitura). Claude, 01/12/2026.
Roda num Python com NumPy (o .venv do projeto ARCH-NEURAL), como subprocesso do Lab. Para cada técnica do banco de contas:
embaralha os sorteios entre os concursos (o acaso, sem exigir a fórmula exata), calcula a chance pelo p_embaralhado do MCR e corrige por muitos testes com o bh do MCR.
Depois compara com a conta exata do Lab. Uso: python conferir_mcr.py <pasta_dados_do_lab> [n_embaralhamentos]  → escreve JSON na saída padrão."""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..")))
NUCLEO_MCR = os.environ.get("LAB_NUCLEO_MCR") or r"E:\PROJETOS\_COMUM\_NUCLEO_MCR"
sys.dont_write_bytecode = True
sys.path.insert(0, NUCLEO_MCR)


def main():
    import numpy as np
    import mcr_nucleo as M
    from lab import contas as C, dados_mega
    pasta = sys.argv[1]
    n_emb = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
    res = dados_mega.Resultados(pasta)
    datas, _ = C.datas_dos_concursos(pasta)
    lab = C.medir(res, datas)
    por_id = {l["id"]: l for l in lab["linhas"]}
    lista = [(c,d) for c,d in res.lista if c in datas]
    n = len(lista)
    D = np.array([[x - 1 for x in d] for _c, d in lista], dtype=np.int64)
    rng = np.random.default_rng(20261201)
    tecs = C.tecnicas()
    linhas, ps = [], []
    idx = np.arange(n)[:, None]
    for tid, t in tecs.items():
        A = np.zeros((n, 60), dtype=bool)
        for i, (c, _d) in enumerate(lista):
            for x in C.aplicar(t, c, datas[c]):
                A[i, x - 1] = True
        obs = int(A[idx, D].sum())
        nulos = np.empty(n_emb)
        for k in range(n_emb):
            nulos[k] = A[idx, D[rng.permutation(n)]].sum()
        # bilateral: o p_embaralhado do MCR é unilateral (quanto maior, mais forte); aplica nos dois lados e dobra o menor
        p = min(1.0, 2 * min(M.p_embaralhado(float(obs), nulos), M.p_embaralhado(float(-obs), -nulos)))
        ps.append(p)
        l = por_id[tid]
        linhas.append({"id": tid, "acertos": obs, "esperado_lab": l["esperado"], "media_dos_embaralhados": round(float(nulos.mean()), 2), "p_lab_exato": l["p"], "p_mcr": round(p, 4)})
    qs = M.bh(ps)
    for l, q in zip(linhas, qs):
        l["q_mcr"] = round(float(q), 4)
        l["q_lab"] = por_id[l["id"]]["p_ajustado"]
        l["veredito_mcr"] = "diferença detectável" if q <= 0.05 else "igual ao acaso"
        l["veredito_lab"] = por_id[l["id"]]["veredito"]
    dif = [abs(l["p_lab_exato"] - l["p_mcr"]) for l in linhas]
    ra = float(np.corrcoef([l["p_lab_exato"] for l in linhas], [l["p_mcr"] for l in linhas])[0, 1]) if len(linhas) > 2 else 1.0
    out = {"tecnicas": len(linhas), "embaralhamentos": n_emb, "nucleo": getattr(M, "VERSAO_NUCLEO", "?"), "maior_diferenca_de_p": round(max(dif), 4),
           "diferenca_media_de_p": round(sum(dif) / len(dif), 4), "correlacao_dos_p": round(ra, 3),
           "com_diferenca_mcr": sum(1 for l in linhas if l["veredito_mcr"] != "igual ao acaso"),
           "com_diferenca_lab": sum(1 for l in linhas if not l["veredito_lab"].startswith("igual")),
           "mesmo_veredito_em_todas": all((l["veredito_mcr"] == "igual ao acaso") == l["veredito_lab"].startswith("igual") for l in linhas),
           "linhas": sorted(linhas, key=lambda x: x["p_mcr"])}
    print(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    main()
