# -*- coding: utf-8 -*-
"""Enche um servidor de TESTE (dados temporários) com jogos de demonstração pela própria API, só para tirar os prints da documentação.
Tudo é simulação (chute aleatório de quem não sabe nada): origem 'simulacao_propria' na documentação. Nunca roda contra os dados reais."""
import json
import random
import sys
import urllib.request

PORTA = int(sys.argv[1]) if len(sys.argv) > 1 else 47875
rnd = random.Random(1201)


def api(acao, **kw):
    req = urllib.request.Request(f"http://127.0.0.1:{PORTA}/api/lab", data=json.dumps(dict(acao=acao, perfil="doug", **kw)).encode(), method="POST", headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())


FORM = ["grade", "hexagonal", "espiral", "circulo3", "hexagono", "pentagono", "quadrado_fixo", "retangulo"]
ORD = ["natural", "freq", "atraso", "espelho", "primos"]
CANS = ["descansado", "normal", "cansado"]
for i, (modo, m) in enumerate([("sistema", 10), ("sistema", 10), ("passado", 10), ("sistema", 10), ("sistema", 6), ("passado", 10)]):
    api("iniciar", dados={"modo": modo, "m": m, "tamanho": 30, "cansaco": CANS[i % 3], "estresse": rnd.randint(1, 4), "hipotese": "marco melhor na colmeia" if i == 1 else ""})
    for n in range(1, 31):
        api("selar", dados={"n": n, "palpite": rnd.sample(range(1, 61), m), "confianca": rnd.randint(1, 5), "tempo_s": round(rnd.uniform(4, 8) + n * 0.15, 1),
                            "formato": FORM[(i + n // 5) % len(FORM)], "ordem": ORD[(i + n) % len(ORD)]})
    api("fechar", cansaco=CANS[(i + 1) % 3])
for tipo, tam in (("zener", 25), ("dado", 30)):
    api("iniciar_simples", dados={"tipo": tipo, "tamanho": tam, "cansaco": "normal"})
    opc = ["circulo", "cruz", "ondas", "quadrado", "estrela"] if tipo == "zener" else list("123456")
    for n in range(1, tam + 1):
        api("selar_simples", dados={"n": n, "palpite": rnd.choice(opc), "confianca": 3, "tempo_s": 3})
    api("fechar_simples", cansaco="normal")
info = api("inicio")
p = info["proximo_concurso"]
api("chute_selar", dados={"concurso_alvo": p, "numeros": [3, 14, 22, 31, 40, 59], "formato": "grade", "ordem": "natural", "cansaco": "normal", "nota": "chute de demonstração"})
api("chute_selar", dados={"concurso_alvo": p + 1, "numeros": [5, 9, 17, 25, 33, 41, 50, 58], "formato": "hexagono", "ordem": "freq", "cansaco": "descansado", "nota": "chute de demonstração"})
api("tecnica_salvar", dados={"nome": "colmeia de manhã (demonstração)", "numeros": [5, 12, 19, 26, 33, 40], "formato": "hexagono", "ordem": "natural", "cor_marcacao": "#90ee90", "cor_matriz": "#2b3440",
                             "tamanho_numeros": "M", "cliques": [{"acao": "marcar", "n": 5, "dt": 0}, {"acao": "marcar", "n": 12, "dt": 2.1}], "linhas": [{"pontos": [0.2, 0.2, 0.7, 0.6], "cor": "#8fb3d9"}],
                             "data_alvo": "", "data_feito": "2026-12-01", "descricao": "técnica de demonstração"})
print("demonstração pronta:", len(api("blocos")["blocos"]), "blocos")
