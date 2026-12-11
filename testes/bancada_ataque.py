# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · bancada de ATAQUE E DEFESA pela porta HTTP (o que um usuário curioso, um erro de tela ou um programa vizinho poderia fazer).
Sobe o servidor de verdade (porta de teste, pastas temporárias, grafos temporários), ataca e confere que: nada devolve erro 500, o alvo trancado nunca
vaza, selar só passa uma vez, os arquivos continuam íntegros e os dados reais não são tocados. Claude, 01/12/2026.
Rodar:  .venv\\Scripts\\python.exe -I testes\\bancada_ataque.py [--rapido]"""
import json
import os
import random
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, ".."))
RAPIDO = "--rapido" in sys.argv
RES = {"gerado_em": time.strftime("%Y-%m-%d %H:%M:%S"), "ataques": {}}
FALHAS = []


def porta_livre():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def post(porta, corpo, rota="/api/lab", bruto=None, timeout=30):
    dados = bruto if bruto is not None else json.dumps(corpo).encode()
    req = urllib.request.Request(f"http://127.0.0.1:{porta}{rota}", data=dados, method="POST", headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read().decode() or "null")
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read().decode() or "null")
        except Exception:
            return e.code, None


def get(porta, caminho):
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{porta}{caminho}", timeout=15) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def achar_alvos_vazados(obj, trilha=""):
    """qualquer dicionário com a chave 'alvo' que não esteja selado/revelado é vazamento."""
    achados = []
    if isinstance(obj, dict):
        if "alvo" in obj and not obj.get("selado") and "acertos" not in obj and "acertou" not in obj:
            achados.append(trilha)
        if "sal" in obj and not obj.get("selado") and "impressao" in obj and "palpite" not in obj:
            achados.append(trilha + "/sal")
        for k, v in obj.items():
            achados += achar_alvos_vazados(v, trilha + "/" + str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            achados += achar_alvos_vazados(v, trilha + f"[{i}]")
    return achados


def registrar(nome, passou, **info):
    RES["ataques"][nome] = dict(passou=bool(passou), **info)
    print(("OK    " if passou else "FALHA ") + nome, json.dumps(info, ensure_ascii=False)[:300], flush=True)
    if not passou:
        FALHAS.append(nome)


def lixo(rnd):
    escolhas = [None, True, False, 0, -1, 1, 7, 10 ** 12, -(10 ** 12), 1.5, float("1e308"), "", "x", "../../etc/passwd", "😀" * 50, "a" * 5000, [], [1, 2, 3], list(range(100)), {}, {"a": 1},
                [None], [[1]], {"n": {"x": 1}}, "1,2,3", list(range(1, 11)), [1] * 10, [0] * 10, [61] * 10, "doug", "visitante", "sistema", "passado", "normal"]
    return rnd.choice(escolhas)


def main():
    pasta = tempfile.mkdtemp(prefix="lab_atk_")
    dados, gep = os.path.join(pasta, "dados"), os.path.join(pasta, "gep")
    os.makedirs(dados), os.makedirs(gep)
    porta = porta_livre()
    env = dict(os.environ, PYTHONUTF8="1", LAB_DADOS=dados, LAB_SAIDA=os.path.join(pasta, "saida"), NUCLEO_GEP_DIR=gep, LAB_PORTA=str(porta), LAB_TARO_DADOS=os.path.join(pasta, "sem_taro"), NUCLEO_SEM_EXPLORER="1")   # nunca abrir o Word de verdade durante o ataque
    log = open(os.path.join(pasta, "servidor.log"), "w", encoding="utf-8")
    srv = subprocess.Popen([sys.executable, "-I", os.path.join(RAIZ, "main.py"), "--sem-janela"], cwd=RAIZ, env=env, stdout=log, stderr=log)
    try:
        for _ in range(60):
            try:
                if get(porta, "/api/ping")[0] == 200:
                    break
            except Exception:
                time.sleep(0.5)
        else:
            raise RuntimeError("servidor não subiu")
        rnd = random.Random(20261201)
        pf = {"perfil": "doug"}

        # 1) caminhos: ninguém lê arquivo de fora da pasta web
        proibidos = ["/../DADOS/blocos_lab.json", "/%2e%2e/DADOS/blocos_lab.json", "/..%5cDADOS%5cblocos_lab.json", "/saida/../../DADOS/blocos_lab.json", "/nucleo/../../LAB.bat",
                     "/%2e%2e%2f%2e%2e%2fmain.py", "/..\\main.py", "/./../main.py", "//etc/passwd", "/C:/Windows/win.ini", "/lab/treino_lab.py", "/main.py", "/DADOS/mega_resultados.csv"]
        vazou = []
        for c in proibidos:
            try:
                st, corpo = get(porta, c)
            except Exception:
                continue
            if st == 200 and (b"selar" in corpo or b"semente_alvos" in corpo or b"concurso;d1" in corpo or b"def " in corpo or b"[fonts]" in corpo):
                vazou.append(c)
        registrar("1_caminhos_proibidos", not vazou, testados=len(proibidos), vazou=vazou)

        # 2) corpo ruim
        casos = {"json_invalido": post(porta, None, bruto=b"{nao e json"), "lista": post(porta, None, bruto=b"[1,2]"), "numero": post(porta, None, bruto=b"7"),
                 "vazio": post(porta, None, bruto=b""), "rota_errada": post(porta, {}, rota="/api/nada"), "acao_vazia": post(porta, {"acao": ""}), "acao_lista": post(porta, {"acao": ["a"]}),
                 "utf8_quebrado": post(porta, None, bruto=b"\xff\xfe{")}
        registrar("2_corpo_ruim", all(st in (400, 404) for st, _ in casos.values()) and all(st != 500 for st, _ in casos.values()), respostas={k: v[0] for k, v in casos.items()})
        try:
            req = urllib.request.Request(f"http://127.0.0.1:{porta}/api/lab", data=b"x", method="POST", headers={"Content-Length": "99999999999"})
            urllib.request.urlopen(req, timeout=5)
            st = 200
        except urllib.error.HTTPError as e:
            st = e.code
        except Exception:
            st = -1
        registrar("2b_corpo_gigante_declarado", st in (413, -1, 400), status=st)

        # 3) bloco aberto: nada entrega o alvo; ordem e repetição
        st, v = post(porta, dict(pf, acao="iniciar", dados={"modo": "sistema", "m": 10, "tamanho": 30, "cansaco": "normal"}))
        assert st == 200, v
        bid = v["id"]
        base = dict(pf, acao="selar", dados={"n": 1, "palpite": list(range(1, 11)), "confianca": 3, "tempo_s": 1, "formato": "grade", "ordem": "natural"})
        respostas = []
        for acao in ("bloco", "inicio", "blocos", "precisao", "mesa", "tecnicas", "chutes", "aprendizado", "poder", "ultimos"):
            respostas.append((acao, post(porta, dict(pf, acao=acao, formato="grade", ordem="natural"))))
        st_res, r_res = post(porta, dict(pf, acao="resultado", id=bid))
        vazados = [(a, achar_alvos_vazados(r)) for a, (s_, r) in respostas if achar_alvos_vazados(r)]
        registrar("3_bloco_aberto_nao_vaza", not vazados and st_res == 400, vazados=vazados, resultado_do_aberto=st_res)
        pulos = [post(porta, dict(base, dados=dict(base["dados"], n=n)))[0] for n in (3, 2, 0, -1, 31, 999)]
        registrar("3b_selar_fora_de_ordem", all(s == 400 for s in pulos), status=pulos)

        # 4) corrida: 40 selagens ao mesmo tempo na mesma tentativa
        out = []

        def tenta(i):
            out.append(post(porta, dict(base, dados=dict(base["dados"], palpite=[((i + k) % 60) + 1 for k in range(10)])))[0])
        ths = [threading.Thread(target=tenta, args=(i,)) for i in range(40)]
        [t.start() for t in ths]
        [t.join() for t in ths]
        registrar("4_corrida_de_selagem", out.count(200) == 1 and out.count(500) == 0, ok=out.count(200), recusadas=out.count(400), erro500=out.count(500))
        sts = []

        def inicia():
            sts.append(post(porta, dict(pf, acao="iniciar", dados={"modo": "sistema", "m": 10, "tamanho": 5, "cansaco": "normal"}))[0])
        ths = [threading.Thread(target=inicia) for _ in range(20)]
        [t.start() for t in ths]
        [t.join() for t in ths]
        registrar("4b_um_bloco_aberto_por_perfil", sts.count(200) == 0 and sts.count(500) == 0, status=sorted(set(sts)))

        # 5) fechar o bloco para liberar; chutes e resultados
        post(porta, dict(pf, acao="fechar", cansaco="normal"))
        info = post(porta, dict(pf, acao="inicio"))[1]
        prox = info["proximo_concurso"]
        passado = [post(porta, dict(pf, acao="chute_selar", dados={"concurso_alvo": c, "numeros": [1, 2, 3, 4, 5, 6], "formato": "grade", "ordem": "natural", "cansaco": "normal"}))[0] for c in (prox - 1, 1, prox + 31, 0)]
        registrar("5_chute_para_o_passado_recusado", all(s == 400 for s in passado), status=passado)
        colar = [post(porta, dict(pf, acao="resultado_colar", concurso=c, dezenas=d))[0] for c, d in ((prox + 5, [1, 2, 3, 4, 5, 6]), (prox, [1, 2, 3]), (prox, [1, 1, 2, 3, 4, 5]), (prox, [0, 1, 2, 3, 4, 5]), (1, [1, 2, 3, 4, 5, 6]), (None, None))]
        registrar("5b_resultado_colado_so_o_proximo", all(s == 400 for s in colar), status=colar)
        st, r = post(porta, dict(pf, acao="chute_selar", dados={"concurso_alvo": prox, "numeros": [3, 14, 22, 31, 40, 59], "formato": "grade", "ordem": "natural", "cansaco": "normal"}))
        cid = r.get("id")
        for acao in ("chute_editar", "chute_apagar", "chute_deletar", "editar_chute"):
            st, _ = post(porta, dict(pf, acao=acao, id=cid))
            if st != 400:
                registrar("5c_chute_selado_nao_edita", False, acao=acao, status=st)
                break
        else:
            registrar("5c_chute_selado_nao_edita", True)

        # 5d) módulos simbólicos e ligação com o MCR: entradas ruins e abusivas dão erro de entrada (400), nunca 500; entradas boas funcionam
        ruins = [("simbolo_iching", {"dados": {"valores": [7, 7, 7]}}), ("simbolo_iching", {"dados": {"valores": "777777"}}), ("simbolo_iching", {"dados": {"metodo": "dados"}}),
                 ("simbolo_runas", {"dados": {"quantas": 0}}), ("simbolo_runas", {"dados": {"quantas": 99}}), ("simbolo_runas", {"dados": {"quantas": "x"}}),
                 ("simbolo_gematria", {"dados": {"texto": "אבג", "metodo": "xyz"}}), ("simbolo_sigilo", {"dados": {"frase": "123 !!"}}), ("simbolo_sigilo", {"dados": {"frase": ""}}),
                 ("simbolo_geometria", {"dados": {"forma": "cubo"}}), ("simbolo_geometria", {"dados": {"forma": "flor", "camadas": 99}}), ("cifra_salvar", {"dados": {"nome": "x", "mapa": {"A": 1000}}}),
                 ("contas_calcular", {"dados": {"data": "ontem", "texto": "x"}}), ("mcr_conferir", {"dados": {"embaralhamentos": 99999999}})]
        sts = [post(porta, dict(pf, acao=a, **kw))[0] for a, kw in ruins]
        registrar("5d_simbolos_entradas_ruins", all(s_ == 400 for s_ in sts), status=sts)
        boas = [("simbolo_iching", {"dados": {"metodo": "moedas"}}), ("simbolo_iching", {"dados": {"valores": [6, 7, 8, 9, 7, 8]}}), ("simbolo_runas", {"dados": {"quantas": 5}}),
                ("simbolo_gematria", {"dados": {"texto": "אהבה"}}), ("simbolo_sigilo", {"dados": {"frase": "eu tenho calma"}}), ("simbolo_geometria", {"dados": {"forma": "metatron"}}),
                ("simbolo_arvore", {}), ("simbolo_hexagramas", {}), ("simbolo_runas_tabela", {}), ("mcr_exportar", {})]
        sts = [post(porta, dict(pf, acao=a, **kw))[0] for a, kw in boas]
        registrar("5e_simbolos_entradas_boas", all(s_ == 200 for s_ in sts), status=sts)
        grande = post(porta, dict(pf, acao="simbolo_sigilo", dados={"frase": "a" * 100000}))[0]
        registrar("5f_frase_gigante_nao_derruba", grande in (200, 400) and get(porta, "/api/ping")[0] == 200, status=grande)

        # 5g) privacidade: a data de nascimento digitada para a numerologia não pode ficar em arquivo, no grafo nem no registro do servidor
        nasc = "1991-02-03"
        r1 = post(porta, dict(pf, acao="contas_numerologia", dados={"nome": "Maria da Silva", "nascimento": nasc, "particulas": True}))
        r2 = post(porta, dict(pf, acao="contas_medir_pessoal", dados={"nascimento": nasc}))
        ruins2 = [post(porta, dict(pf, acao="contas_numerologia", dados={"nome": "", "nascimento": nasc}))[0], post(porta, dict(pf, acao="contas_numerologia", dados={"nome": "Ana", "nascimento": "x"}))[0],
                  post(porta, dict(pf, acao="contas_medir_pessoal", dados={"nascimento": "2999-01-01"}))[0], post(porta, dict(pf, acao="contas_numerologia", dados={"nome": ["a"], "nascimento": nasc}))[0]]
        achou = []
        for raiz_, _dirs, arqs in os.walk(pasta):
            for a in arqs:
                try:
                    with open(os.path.join(raiz_, a), "rb") as fh:
                        if nasc.encode() in fh.read():
                            achou.append(os.path.join(raiz_, a))
                except OSError:
                    pass
        registrar("5g_nascimento_nao_e_guardado", r1[0] == 200 and r2[0] == 200 and all(x_ == 400 for x_ in ruins2) and not achou, numerologia=r1[0], medida=r2[0], ruins=ruins2, achado_em=achou)

        # 5h) pausas para a vista, ligações aprendidas e "minha técnica": entradas ruins = 400, boas = 200
        ruins3 = [("contas_minha_tecnica", {"dados": {"bases": [], "mapeamento": "mesma_raiz"}}), ("contas_minha_tecnica", {"dados": {"bases": ["x"], "mapeamento": "mesma_raiz"}}),
                  ("contas_minha_tecnica", {"dados": {"bases": "data", "mapeamento": "mesma_raiz"}}), ("contas_minha_tecnica", {"dados": {"bases": ["data", "data"], "mapeamento": "mesma_raiz"}}),
                  ("contas_minha_tecnica", {"dados": {"bases": ["data"], "mapeamento": "zzz"}}), ("contas_minha_tecnica", {"dados": {"bases": ["data", "dia"], "mapeamento": "mesma_raiz", "operacao": "xor"}}),
                  ("contas_minha_tecnica", {"dados": {"bases": ["data", "semana", "dia", "mes_dia"], "mapeamento": "mesma_raiz"}})]
        sts3 = [post(porta, dict(pf, acao=a, **kw))[0] for a, kw in ruins3]
        registrar("5h_minha_tecnica_entradas_ruins", all(x_ == 400 for x_ in sts3), status=sts3)
        boas3 = [("exercicios_vista", {}), ("aprendizado_ligacoes", {}), ("contas_recortes", {}), ("contas_minha_tecnica", {"dados": {"bases": ["data", "semana"], "mapeamento": "mesma_raiz", "operacao": "intersecao"}})]
        sts4 = [post(porta, dict(pf, acao=a, **kw)) for a, kw in boas3]
        k_antes = sts4[2][1].get("recortes_olhados")
        k_depois = post(porta, dict(pf, acao="contas_recortes"))[1].get("recortes_olhados")
        registrar("5i_minha_tecnica_entradas_boas", all(x_[0] == 200 for x_ in sts4) and k_depois >= 99 and k_depois > (k_antes or 0), status=[x_[0] for x_ in sts4], recortes_antes=k_antes, recortes_depois=k_depois)

        # 5j) manual: em teste só devolve o caminho (o arquivo existe e é um .docx de verdade)
        st_m, r_m = post(porta, dict(pf, acao="abrir_manual"))
        ok_m = st_m == 200 and str(r_m.get("arquivo", "")).endswith("MANUAL_LABORATORIO_ESOTERICO.docx") and os.path.exists(r_m["arquivo"])
        if ok_m:
            with open(r_m["arquivo"], "rb") as fh:
                ok_m = fh.read(2) == b"PK"
        registrar("5j_manual_existe_e_abre", ok_m, status=st_m)

        # 5k) mesas novas (sigilos e pêndulo, 06/12): entradas ruins = 400, boas = 200, o alvo do pêndulo não vaza e a selagem em corrida passa uma vez só
        ruins5 = [("sig_gerar", {"dados": {"metodo": m_, "frase": f_, "semente": sm_}}) for m_, f_, sm_ in (("zzz", "a", 1), ("roda", "", 1), ("roda", "123", 1), ("roda", "a", -5), ("roda", "a", 99999), ("roda", "a", "x"), ("roda", "a", True), ("roda", ["a"], 1))]
        ruins5 += [("sig_ver", {"id": "nao_existe"}), ("pen_grafico", {"dados": {"id": "nao_existe"}}), ("pen_previa", {"dados": {"rotulos": "a"}}),
                   ("pen_previa", {"dados": {"rotulos": "a,a"}}), ("pen_previa", {"dados": {"rotulos": "a,b", "forma": "cubo"}}), ("pen_iniciar", {"dados": {"grafico": "nao_existe", "tamanho": 20}}), ("pen_iniciar", {"dados": {"grafico": "sim_nao", "tamanho": 4}}), ("pen_iniciar", {"dados": {"grafico": "sim_nao", "tamanho": 101}}),
                   ("pen_iniciar", {"dados": {"grafico": "sim_nao", "tamanho": "x"}}), ("pen_iniciar", {"dados": {"grafico": "sim_nao", "tamanho": 20, "instrumento": "bola"}}),
                   ("pen_selar", {"dados": {"n": 1, "palpite": 0}}), ("pen_fechar", {}), ("pen_proprio_salvar", {"dados": {"rotulos": "so_um"}})]
        sts5 = [post(porta, dict(pf, acao=a, **kw))[0] for a, kw in ruins5]
        registrar("5k_mesas_entradas_ruins", all(x_ == 400 for x_ in sts5), status=sts5)
        arq = [post(porta, dict(pf, acao=a, id="nao_existe")) for a in ("sig_arquivar", "pen_proprio_arquivar")]
        registrar("5k2_arquivar_inexistente_nao_apaga_nada", all(st_ == 200 and r_.get("ok") is False for st_, r_ in arq), respostas=[(st_, r_) for st_, r_ in arq])
        vis = [post(porta, {"acao": a, "perfil": "visitante", **kw})[0] for a, kw in (("sig_salvar", {"dados": {"metodo": "roda", "frase": "calma"}}), ("pen_iniciar", {"dados": {"grafico": "sim_nao", "tamanho": 20}}),
                                                                                       ("pen_proprio_salvar", {"dados": {"rotulos": "a,b"}}))]
        registrar("5l_visitante_nao_grava_nas_mesas", all(x_ == 400 for x_ in vis), status=vis)
        boas5 = [("sig_catalogo", {}), ("sig_gerar", {"dados": {"metodo": "kamea", "frase": "calma", "planeta": "lua"}}), ("sig_galeria", {}), ("sig_comparar", {}), ("sig_lista", {}),
                 ("pen_catalogo", {}), ("pen_grafico", {"dados": {"id": "alfabeto", "claro": True}}), ("pen_previa", {"dados": {"rotulos": "a,b,c"}}), ("pen_comparar", {}), ("pen_historico", {}), ("pen_precisao", {}), ("pen_ver", {})]
        sts5b = [post(porta, dict(pf, acao=a, **kw))[0] for a, kw in boas5]
        registrar("5m_mesas_entradas_boas", all(x_ == 200 for x_ in sts5b), status=sts5b)
        st_i, v_i = post(porta, dict(pf, acao="pen_iniciar", dados={"grafico": "numeros_0a9", "tamanho": 20, "instrumento": "pendulo"}))
        leaks = []
        for acao in ("pen_ver", "pen_historico", "pen_precisao", "pen_catalogo"):
            leaks += achar_alvos_vazados(post(porta, dict(pf, acao=acao))[1], acao)
        leaks += achar_alvos_vazados(v_i, "pen_iniciar")
        registrar("5n_pendulo_alvo_nao_vaza", st_i == 200 and not leaks and '"alvo"' not in json.dumps(v_i["atual"]), vazou=leaks)
        out5 = []

        def sela5(i):
            out5.append(post(porta, dict(pf, acao="pen_selar", dados={"n": 1, "palpite": i % 10}))[0])
        ths = [threading.Thread(target=sela5, args=(i,)) for i in range(40)]
        [t.start() for t in ths]
        [t.join() for t in ths]
        registrar("5o_pendulo_corrida_de_selagem", out5.count(200) == 1 and out5.count(500) == 0, ok=out5.count(200), recusadas=out5.count(400), erro500=out5.count(500))
        post(porta, dict(pf, acao="pen_fechar"))
        grande5 = [post(porta, dict(pf, acao="sig_gerar", dados={"metodo": m_, "frase": "a" * 100000}))[0] for m_ in ("letras", "roda", "kamea", "ponto")]
        registrar("5p_frase_gigante_nas_mesas", all(x_ in (200, 400) for x_ in grande5) and get(porta, "/api/ping")[0] == 200, status=grande5)

        # 6) fuzz: milhares de chamadas com lixo
        ACOES = ["sig_catalogo", "sig_gerar", "sig_galeria", "sig_comparar", "sig_salvar", "sig_lista", "sig_ver", "sig_arquivar", "pen_catalogo", "pen_grafico", "pen_comparar", "pen_previa", "pen_proprio_salvar", "pen_proprio_arquivar", "pen_iniciar", "pen_ver", "pen_selar", "pen_fechar", "pen_historico", "pen_precisao", "inicio", "mesa", "iniciar", "bloco", "selar", "revisar", "fechar", "resultado", "blocos", "precisao", "iniciar_simples", "bloco_simples", "selar_simples", "fechar_simples", "poder",
                 "tecnica_salvar", "tecnicas", "tecnica_ver", "tecnica_arquivar", "chute_selar", "chutes", "chute_arquivar", "resultado_colar", "atualizar_fonte", "ultimos", "aprendizado", "formatos", "simbolo_iching", "simbolo_hexagramas", "simbolo_runas", "simbolo_runas_tabela", "simbolo_runas_escrever", "simbolo_gematria", "simbolo_arvore", "simbolo_sigilo", "simbolo_geometria", "contas_lista", "contas_calcular", "cifra_salvar", "condicoes", "mcr_ultima", "contas_numerologia", "contas_medir_pessoal", "aprendizado_ligacoes", "exercicios_vista", "contas_recortes", "contas_minha_tecnica", "abrir_manual"]
        n = 1500 if RAPIDO else 6000
        cont = {"500": 0, "200": 0, "400": 0, "outro": 0}
        vazaram = []
        t0 = time.time()
        for _ in range(n):
            corpo = {"acao": rnd.choice(ACOES + [lixo(rnd)] if rnd.random() < .1 else ACOES), "perfil": rnd.choice(["doug", "doug", "visitante", lixo(rnd)])}
            for k in rnd.sample(["dados", "id", "n", "m", "formato", "ordem", "cansaco", "palpite", "texto", "concurso", "dezenas", "semente"], rnd.randint(0, 5)):
                corpo[k] = lixo(rnd)
            if rnd.random() < .6:
                corpo["dados"] = {k: lixo(rnd) for k in rnd.sample(["n", "palpite", "m", "tamanho", "cansaco", "modo", "numeros", "nome", "formato", "ordem", "confianca", "tempo_s", "tipo", "concurso_alvo", "cliques", "linhas",
                                                                      "cor_marcacao", "estresse", "hipotese", "frase", "metodo", "grafico", "instrumento", "rotulos", "forma", "planeta", "linha", "elementos", "claro", "tam", "esconder_frase", "id"], rnd.randint(0, 8))}
            if corpo["acao"] in ("atualizar_fonte",) and rnd.random() < .9:
                continue
            st, r = post(porta, corpo)
            cont["200" if st == 200 else "400" if st in (400, 503) else "500" if st == 500 else "outro"] += 1
            if st == 200:
                v = achar_alvos_vazados(r)
                if v:
                    vazaram.append((corpo["acao"], v))
        vivo = get(porta, "/api/ping")[0] == 200
        registrar("6_fuzz_sem_erro_500", cont["500"] == 0 and vivo, chamadas=n, **{"respostas_" + k: v for k, v in cont.items()}, segundos=round(time.time() - t0, 1))
        registrar("6b_fuzz_nao_vaza_alvo", not vazaram, exemplos=vazaram[:3])

        # 7) integridade dos arquivos depois de tudo
        bom = True
        detalhe = {}
        for nome in ("blocos_lab.json", "blocos_simples.json", "chutes.json", "tecnicas.json", "sigilos_biblioteca.json", "pendulo_blocos.json", "pendulo_graficos.json"):
            c = os.path.join(dados, nome)
            if os.path.exists(c):
                try:
                    json.load(open(c, encoding="utf-8"))
                    detalhe[nome] = "ok"
                except Exception as e:
                    bom, detalhe[nome] = False, str(e)
        sobras = [f for f in os.listdir(dados) if f.endswith(".tmp")]
        registrar("7_arquivos_integros", bom and not sobras, **detalhe, tmp_sobrando=sobras)
        # 8) o fuzz não deixou nenhum selado com palpite diferente do tamanho do bloco
        b = json.load(open(os.path.join(dados, "blocos_lab.json"), encoding="utf-8"))["blocos"]
        errados = [(x["id"], t["n"]) for x in b for t in x["tentativas"] if t["selado"] and (len(t["palpite"]) != x["m"] or t["acertos"] != len(set(t["palpite"]) & set(t["alvo"])))]
        registrar("8_nenhum_selado_inconsistente", not errados, blocos=len(b), errados=errados[:3])
    finally:
        srv.terminate()
        try:
            srv.wait(10)
        except Exception:
            srv.kill()
        log.close()
        logtxt = open(os.path.join(pasta, "servidor.log"), encoding="utf-8", errors="replace").read()
        RES["log_do_servidor_tem_traceback"] = "Traceback" in logtxt
        import re as _re
        RES["erros_distintos_no_log"] = sorted({l.strip() for l in logtxt.splitlines() if _re.match(r"^\w*(Error|Exception)", l.strip())})[:15]
        for e in RES["erros_distintos_no_log"]:
            print("  log do servidor:", e)
        shutil.rmtree(pasta, ignore_errors=True)
    RES["tudo_passou"] = not FALHAS
    with open(os.path.join(AQUI, "resultado_bancada_ataque.json"), "w", encoding="utf-8") as f:
        json.dump(RES, f, ensure_ascii=False, indent=1)
    print("TUDO PASSOU" if not FALHAS else "FALHAS: " + ", ".join(FALHAS), "| traceback no log do servidor:", RES["log_do_servidor_tem_traceback"])
    return 0 if not FALHAS else 1


if __name__ == "__main__":
    sys.exit(main())
