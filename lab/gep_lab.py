# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · estrutura do grafo de aprendizado (CONTRATO GEP V1). Claude, 01/12/2026.
Arquivo: laboratorio.gep.sqlite na pasta NERAEL_GEP do disco E (NUCLEO_GEP_DIR muda a pasta só em teste). O programa NUNCA escreve no cérebro (.ngb).

Aqui só se SEMEIA a estrutura (origem 'claude_infraestrutura', não é aprendizado): as 60 dezenas, os 14 formatos de mesa, as 11 ordens, os tipos
de treino e as regras de honestidade. O que o grafo aprende de verdade entra durante o uso (origem 'uso_programa') e na conferência dos chutes
(origem 'douglas_feedback'): o peso de cada ligação formato–ordem–condição–acerto só muda pela DIFERENÇA ao acaso. Dado simulado entra como
'simulacao_propria'. Nada aqui é aprendizado do Nerael."""
import os
import sys

from . import formatos as F

GEP_DIR = os.getenv("LAB_GEP_DIR") or r"C:\Users\Douglas\Downloads\ARCH-NEURAL 3D-MNLS v3\FORJA\CONTRATO_GRAFO_PROGRAMAS"


def caminho():
    return os.path.join(os.environ.get("NUCLEO_GEP_DIR", r"E:\NERAEL_GEP"), "laboratorio.gep.sqlite")


def semear():
    if GEP_DIR not in sys.path:
        sys.path.insert(0, GEP_DIR)
    from gep import GEP
    g = GEP("laboratorio", caminho(), versao_programa="V1", autor="laboratorio")
    try:
        if g.con.execute("SELECT 1 FROM gep_nos WHERE id='laboratorio:regra_acaso'").fetchone():
            return False
        ci = "claude_infraestrutura"
        with g.lote():
            raiz_d = g.no("dezenas_1_a_60", "as 60 dezenas da Mega-Sena", camada="dezenas", origem=ci)
            raiz_f = g.no("formatos_de_mesa", "os formatos de mesa (reorganização visual das 60 dezenas)", camada="formatos", origem=ci)
            raiz_o = g.no("ordens_das_dezenas", "as ordens em que as dezenas ocupam a mesa", camada="ordens", origem=ci)
            for n in range(1, 61):
                nid = g.no(f"dezena_{n:02d}", f"dezena {n:02d}", camada="dezenas", fatos={"par": n % 2 == 0, "terminacao": n % 10}, origem=ci)
                g.aresta(nid, raiz_d, "parte_de", 1.0, origem=ci)
            for k, nome in F.FORMATOS.items():
                g.aresta(g.no(f"formato_{k}", "formato de mesa: " + nome, camada="formatos", origem=ci), raiz_f, "parte_de", 1.0, origem=ci)
            for k, nome in F.ORDENS.items():
                g.aresta(g.no(f"ordem_{k}", "ordem das dezenas: " + nome, camada="ordens", origem=ci), raiz_o, "parte_de", 1.0, origem=ci)
            for k, nome in (("modo_sistema", "sorteio do programa (6 de 60, trancado antes)"), ("modo_passado", "passado às cegas (concurso real escondido)"),
                            ("tipo_zener", "cartas de Zener (1 em 5)"), ("tipo_dado", "número do dado (1 em 6)")):
                g.no(k, nome, camada="tipos", origem=ci)
            g.no("regra_acaso", "todo acerto é medido contra o que o acaso daria (hipergeométrica exata); o peso só muda pela diferença", tipo="regra", camada="regras", origem=ci)
            g.no("regra_selo", "o alvo é sorteado e trancado antes do palpite, com impressão sha256 à mostra", tipo="regra", camada="regras", origem=ci)
            g.no("regra_m_fixo", "o número de dezenas marcadas (m) é fixado antes do bloco; blocos com m diferente nunca se somam", tipo="regra", camada="regras", origem=ci)
            g.no("regra_recortes", "olhar muitos recortes infla o acerto: n fixo, hipótese antes, correção de Benjamini–Hochberg e confirmação em dados novos",
                 tipo="regra", camada="regras", origem=ci)
            g.no("regra_tom_honesto", "o texto nunca diz que prevê; o resultado esperado é igual ao acaso até os dados dizerem o contrário", tipo="regra", camada="regras", origem=ci)
            g.variavel("m_padrao", 10, 1, 30, "dezenas", origem=ci)
        return True
    finally:
        g.fechar()


def semear_simbolos():
    """estrutura dos módulos simbólicos (M6) no mesmo grafo: 8 trigramas, 64 hexagramas, 24 runas em 3 ættir, 10 sefirot e os 22 caminhos. Origem claude_infraestrutura."""
    if GEP_DIR not in sys.path:
        sys.path.insert(0, GEP_DIR)
    from gep import GEP
    from . import simbolos as S
    g = GEP("laboratorio", caminho(), versao_programa="V1", autor="laboratorio")
    try:
        if g.con.execute("SELECT 1 FROM gep_nos WHERE id='laboratorio:regra_simbolos'").fetchone():
            return False
        ci = "claude_infraestrutura"
        with g.lote():
            raiz = g.no("modulos_simbolicos", "módulos simbólicos (tradições culturais; não indicam dezena)", camada="simbolos", origem=ci)
            tri = {}
            for k, t in S.TRIGRAMAS.items():
                tri[k] = g.no(f"iching_tri_{k}", f"trigrama {t['nome']} ({t['imagem']})", camada="iching", fatos={"linhas": "".join(map(str, t["linhas"]))}, origem=ci)
                g.aresta(tri[k], raiz, "parte_de", 1.0, origem=ci)
            for n in range(1, 65):
                b, c = S.trigramas_do_hexagrama(n)
                pin, pt = S.NOMES_HEX[n]
                h = g.no(f"iching_hex_{n:02d}", f"hexagrama {n}: {pin} ({pt})", camada="iching", fatos={"numero": n}, origem=ci)
                g.aresta(h, tri[b], "parte_de", 1.0, fatos={"posicao": "baixo"}, origem=ci)
                g.aresta(h, tri[c], "parte_de", 1.0, fatos={"posicao": "cima"}, origem=ci)
            aett = {a: g.no(f"runa_aett_{a}", S.AETTIR[a], camada="runas", origem=ci) for a in (1, 2, 3)}
            for r in S.tabela_runas():
                nid = g.no("runa_" + r["nome"].lower(), f"runa {r['nome']} ({r['simbolo']})", camada="runas", fatos={"posicao": r["n"]}, origem=ci)
                g.aresta(nid, aett[r["aett"]], "parte_de", 1.0, origem=ci)
            sf = {}
            for i, (n, pt, _x, _y) in enumerate(S.SEFIROT):
                sf[i + 1] = g.no(f"sefira_{n.lower()}", f"sefirá {n} ({pt})", camada="cabala", origem=ci)
                g.aresta(sf[i + 1], raiz, "parte_de", 1.0, origem=ci)
            for k, (a, b, letra) in enumerate(S.CAMINHOS):
                g.aresta(sf[a], sf[b], "coativacao", 1.0, fatos={"caminho": 11 + k, "letra": S.NOMES_LETRAS[letra], "valor": S.HEBRAICO[letra]}, origem=ci)
            g.no("regra_simbolos", "tradição simbólica: o programa mostra a conta e a origem; nunca afirma poder nem indica dezena", tipo="regra", camada="regras", origem=ci)
        return True
    finally:
        g.fechar()


def ligacoes(arquivo, limite=15):
    """lê (só leitura) as ligações que o USO mais reforçou ou enfraqueceu no grafo do Lab, com o número de vezes. Poucas vezes não é padrão: a tela avisa."""
    import sqlite3
    from pathlib import Path
    if not os.path.exists(arquivo):
        return []
    con = sqlite3.connect(Path(os.path.abspath(arquivo)).as_uri() + "?mode=ro", uri=True)
    try:
        nomes = dict(con.execute("SELECT id, texto FROM gep_nos").fetchall())
        linhas = con.execute("SELECT de, para, peso, usos, sucessos, falhas FROM gep_arestas WHERE tipo='coativacao' AND (sucessos+falhas)>0 "
                             "AND de NOT LIKE '%:regra_%' AND para NOT LIKE '%:regra_%' ORDER BY ABS(sucessos-falhas) DESC, usos DESC LIMIT ?", (int(limite),)).fetchall()
        eps = con.execute("SELECT COUNT(*) FROM gep_episodios").fetchone()[0]
    finally:
        con.close()
    return {"episodios": eps, "ligacoes": [{"de": nomes.get(a, a)[:80], "para": nomes.get(b, b)[:80], "peso": round(p, 3), "usos": u, "sucessos": s, "falhas": f} for a, b, p, u, s, f in linhas]}
