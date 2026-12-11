# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · ligação com o MCR (M5). Claude, 01/12/2026. O Lab NUNCA escreve nas pastas do MCR: entrega os arquivos em SAIDA\\para_o_MCR e lê o resultado do MCR só em leitura.
1) exportar: tabela por concurso com os acertos de cada técnica do banco de contas (uma coluna c_<técnica> por técnica, como o MCR lê famílias) + catálogo.
2) conferir: roda a conferência independente pelo núcleo de acaso do MCR (mcr_nucleo, só leitura) num subprocesso com NumPy e compara com a conta exata do Lab."""
import csv
import datetime
import json
import os
import re
import subprocess

from . import armazem, contas as C

PY_NUMPY = os.environ.get("LAB_PY_NUMPY") or r"C:\Users\Douglas\Downloads\ARCH-NEURAL 3D-MNLS v3\.venv\Scripts\python.exe"
NUCLEO_MCR = os.environ.get("LAB_NUCLEO_MCR") or r"E:\PROJETOS\_COMUM\_NUCLEO_MCR"


def coluna(tid):
    # "&" (cruzamento) e "+" (mapeamento) viram marcas diferentes, senão "concurso_data+x" e "concurso&data+x" colidem
    return "c_" + re.sub(r"[^a-z0-9_]+", "_", tid.lower().replace("&", "_e_").replace("+", "__")).strip("_")


def exportar(pasta_dados, pasta_saida, resultados):
    """tabela por concurso: c_<técnica> = acertos (0 a 6) e n_<técnica> = QUANTAS dezenas a técnica marcou naquele concurso (o esperado muda por concurso: n × 6/60).
    O catálogo traz a média, o mínimo e o máximo de n e o esperado médio; a primeira versão usava só o n de UM concurso e errava o esperado das técnicas de cruzamento (pedido do MCR)."""
    datas, origem = C.datas_dos_concursos(pasta_dados)
    tecs = C.tecnicas()
    os.makedirs(pasta_saida, exist_ok=True)
    cols = {tid: coluna(tid) for tid in tecs}
    ncols = {tid: "n_" + c[2:] for tid, c in cols.items()}
    if len(set(cols.values())) != len(cols):
        raise ValueError("nomes de coluna repetidos")
    linhas, stats = [], {tid: {"soma_n": 0, "min": 99, "max": 0, "soma_acertos": 0, "jogos": 0} for tid in tecs}
    for c, d in resultados.lista:
        cs, ns = [], []
        for tid, t in tecs.items():
            if c in datas:
                dz = C.aplicar(t, c, datas[c])
                a = len(set(dz) & set(d))
                cs.append(a)
                ns.append(len(dz))
                st = stats[tid]
                st["soma_n"] += len(dz)
                st["min"], st["max"] = min(st["min"], len(dz)), max(st["max"], len(dz))
                st["soma_acertos"] += a
                st["jogos"] += 1
            else:
                cs.append("")
                ns.append("")
        linhas.append([c, datas.get(c, ""), *d, *cs, *ns])
    arq = os.path.join(pasta_saida, "tecnicas_por_concurso.csv")
    tmp = arq + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["concurso", "data", "d1", "d2", "d3", "d4", "d5", "d6"] + list(cols.values()) + list(ncols.values()))
        w.writerows(linhas)
    os.replace(tmp, arq)
    with open(os.path.join(pasta_saida, "tecnicas_catalogo.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["coluna_acertos", "coluna_n_dezenas", "id", "nome", "tipo", "n_medio", "n_minimo", "n_maximo", "esperado_medio_por_jogo", "acertos_medios_observados", "jogos"])
        for tid, t in tecs.items():
            st = stats[tid]
            j = max(st["jogos"], 1)
            w.writerow([cols[tid], ncols[tid], tid, t["nome"], t["tipo"], round(st["soma_n"] / j, 3), st["min"], st["max"], round(st["soma_n"] / j * 6 / 60, 3), round(st["soma_acertos"] / j, 3), st["jogos"]])
    linhas_leia = [
        "# Entrega do Laboratório Esotérico para o MCR (01/12/2026, versão 2)",
        "",
        "- `tecnicas_por_concurso.csv` (separador `;`): um concurso por linha, com data, as 6 dezenas e, para cada técnica, DUAS colunas: `c_<técnica>` = acertos (0 a 6) que a técnica teria dado e `n_<técnica>` = quantas dezenas ela marcou naquele concurso.",
        "- O esperado muda por concurso: com n dezenas marcadas de 60 e 6 sorteadas, o esperado de acertos é n × 6/60 = n/10 e a variância é n × (6/60) × (54/60) × (60 − n)/59 (hipergeométrica). As técnicas de cruzamento (união de duas) marcam de 6 a 14 dezenas conforme o concurso; por isso o n é por concurso.",
        "- `tecnicas_catalogo.csv`: de onde vem cada coluna, com n médio, mínimo e máximo, o esperado médio por jogo e a média de acertos observada. (A versão 1 trazia o n de um concurso só e subestimava pela metade o esperado de 7 técnicas de cruzamento; corrigido.)",
        "- Origem dos dados: sorteios do MCR (cópia do Lab com sha256) e datas de " + ", ".join(origem) + ".",
        "- O Lab não escreve nas pastas do MCR. Quem quiser usar copia estes arquivos.",
        "- Resultado esperado: igual ao acaso. Nada aqui prevê sorteio.",
    ]
    with open(os.path.join(pasta_saida, "LEIA-ME.md"), "w", encoding="utf-8") as f:
        f.write(chr(10).join(linhas_leia) + chr(10))
    return {"pasta": pasta_saida, "linhas": len(resultados.lista), "tecnicas": len(tecs), "colunas": 8 + 2 * len(tecs), "arquivos": ["tecnicas_por_concurso.csv", "tecnicas_catalogo.csv", "LEIA-ME.md"],
            "gerado_em": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}


def conferir(pasta_dados, embaralhamentos=1000, timeout=900):
    """conferência independente pelo núcleo do MCR (subprocesso com NumPy)."""
    if not os.path.exists(PY_NUMPY):
        raise RuntimeError("Faltou o Python com NumPy: " + PY_NUMPY)
    if not os.path.exists(os.path.join(NUCLEO_MCR, "mcr_nucleo.py")):
        raise RuntimeError("Faltou o núcleo do MCR: " + NUCLEO_MCR)
    script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "conferir_mcr.py")
    r = subprocess.run([PY_NUMPY, script, pasta_dados, str(int(embaralhamentos))], capture_output=True, text=True, encoding="utf-8", timeout=timeout, env=dict(os.environ, PYTHONUTF8="1"))
    if r.returncode != 0:
        raise RuntimeError("A conferência pelo MCR falhou: " + (r.stderr or "")[-400:])
    out = json.loads(r.stdout.strip().splitlines()[-1])
    armazem.gravar(os.path.join(pasta_dados, "ultima_conferencia_mcr.json"), out)
    return out
