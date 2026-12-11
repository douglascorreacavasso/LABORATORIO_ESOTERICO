# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · bancada de honestidade da mesa de pêndulo. Claude, 06/12/2026.
Um "pendulista" que só chuta (aleatório, ou sempre a mesma posição) faz milhares de testes cegos. Se o programa for honesto, a fração de testes que ele chama de
"acima do acaso" (p < 0,05) tem de ficar perto de 5% (um pouco menos, pois a binomial é discreta), e o acerto médio tem de ficar em 1/N.
Também confere que um palpite fixo não acerta mais que o acaso (o alvo é sorteado por tentativa)."""
import json
import os
import random
import sys
import tempfile
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..")))
from lab import pendulo_mesa as PN  # noqa: E402

N_SESSOES = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
TAM = 20
res = {"gerado_em": time.strftime("%Y-%m-%d %H:%M:%S"), "sessoes_por_caso": N_SESSOES, "tentativas_por_sessao": TAM, "casos": {}}
ok = True
for gid, nome in (("sim_nao", "sim/não/reformule (3 posições)"), ("numeros_0a9", "números 0 a 9 (10 posições)"), ("alfabeto", "alfabeto (26 posições)")):
    for modo in ("aleatorio", "sempre_a_primeira"):
        m = PN.MesaPendulo(tempfile.mkdtemp(), lambda p, gravar=True: p)
        rnd = random.Random(7)
        n_pos = len(next(g for g in PN.P.GRAFICOS if g["id"] == gid)["rotulos"])
        acima = acertos = tentativas = 0
        for _ in range(N_SESSOES):
            m.iniciar("doug", {"grafico": gid, "tamanho": TAM}, [])
            for n in range(1, TAM + 1):
                pal = rnd.randrange(n_pos) if modo == "aleatorio" else 0
                r = m.selar("doug", {"n": n, "palpite": pal})
                acertos += 1 if r["tentativa"]["acertou"] else 0
                tentativas += 1
            h = m.historico("doug")[0]
            if h["p_valor"] < 0.05:
                acima += 1
        frac = acima / N_SESSOES
        media = acertos / tentativas
        esperado = 1 / n_pos
        passou = frac <= 0.08 and abs(media - esperado) < 4 * (esperado * (1 - esperado) / tentativas) ** 0.5
        ok &= passou
        res["casos"][f"{gid}:{modo}"] = {"posicoes": n_pos, "acerto_medio": round(media, 4), "acaso": round(esperado, 4), "testes_chamados_acima_do_acaso": round(frac, 4), "passou": passou}
        print(("OK    " if passou else "FALHA ") + f"{nome} · {modo}: acerto médio {media:.4f} (acaso {esperado:.4f}) · testes 'acima do acaso' {frac:.2%}", flush=True)
res["tudo_passou"] = ok
with open(os.path.join(AQUI, "resultado_bancada_pendulo_acaso.json"), "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
print("TUDO PASSOU" if ok else "FALHAS")
sys.exit(0 if ok else 1)
