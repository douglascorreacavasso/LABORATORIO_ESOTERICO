# -*- coding: utf-8 -*-
"""LABORATÓRIO ESOTÉRICO · mesa livre da tela original (técnicas anotadas) e CHUTE SELADO para concursos futuros. Claude, 01/12/2026.

Na tela original da Mega (Tkinter) o doug marcava números com cor, desenhava linhas, anotava "nome da técnica, data alvo, data feito, descrição" e salvava
"meu chute". Isso vem para cá SEM gravar em Excel nem na pasta da Mega: tudo em DADOS\\ do Lab. O que muda (lógica melhorada):
- cada chute é SELADO (impressão sha256, data e hora) antes do resultado e nunca é editado nem apagado (só arquivado);
- o programa confere sozinho quando o resultado do concurso aparece (cópia atualizada do MCR ou resultado colado) e compara com o acaso exato;
- a técnica guarda também os tempos entre cliques, o formato e a ordem usados (viram condições para a análise honesta).
Chute do futuro = alvo ainda não sorteado quando o palpite é selado (série própria, com o seu acaso)."""
import datetime
import hashlib
import json
import secrets
import threading

from .entrada import inteiro, real
from . import armazem, estatistica as E, formatos as F

MAX_NUMEROS = 30
MAX_CLIQUES = 400
MAX_LINHAS = 60


def agora():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def _numeros(lista, minimo=1, maximo=MAX_NUMEROS, rotulo="Números"):
    if not isinstance(lista, (list, tuple)) or any(isinstance(x, bool) or not isinstance(x, int) for x in lista):
        raise ValueError(f"{rotulo}: mande uma lista de números inteiros.")
    if len(set(lista)) != len(lista):
        raise ValueError(f"{rotulo}: número repetido.")
    if any(not 1 <= x <= 60 for x in lista):
        raise ValueError(f"{rotulo}: dezenas de 1 a 60.")
    if not minimo <= len(lista) <= maximo:
        raise ValueError(f"{rotulo}: de {minimo} a {maximo} dezenas (agora {len(lista)}).")
    return [int(x) for x in lista]


def _cor(c, padrao):
    c = str(c or padrao)
    if len(c) == 7 and c[0] == "#" and all(h in "0123456789abcdefABCDEF" for h in c[1:]):
        return c.lower()
    raise ValueError("cor inválida")


def _data(txt):
    txt = str(txt or "").strip()
    if not txt:
        return ""
    try:
        return datetime.date.fromisoformat(txt).isoformat()
    except ValueError:
        raise ValueError("Data no formato AAAA-MM-DD.")


class MesaLivre:
    def __init__(self, pasta_dados, resultados, perfil_ok, gep=None, gep_treino=None):
        self.pasta, self.res, self._perfil_ok = pasta_dados, resultados, perfil_ok
        self.gep, self.gep_treino = gep, gep_treino
        self.trava = threading.RLock()
        self.aviso_gep = ""

    def _arq(self, nome):
        import os
        return os.path.join(self.pasta, nome)

    def _pedir(self, fio, pedido):
        if not fio:
            return None
        try:
            return fio.pedir(pedido)
        except Exception as e:
            self.aviso_gep = str(e)
            return None

    # ------------------------------------------------------------------ técnicas (diário da mesa, fora do medidor)
    def _tecnicas(self):
        return armazem.ler(self._arq("tecnicas.json"), {"tecnicas": []})["tecnicas"]

    def salvar_tecnica(self, perfil, d):
        perfil = self._perfil_ok(perfil)
        numeros = _numeros(d.get("numeros"), 1, MAX_NUMEROS)
        nome = str(d.get("nome", "")).strip()[:80]
        if not nome:
            raise ValueError("Dê um nome à técnica.")
        cliques = []
        if not isinstance(d.get("cliques") or [], list) or not isinstance(d.get("linhas") or [], list):
            raise ValueError("Cliques e linhas precisam ser listas.")
        for c in (d.get("cliques") or [])[:MAX_CLIQUES]:
            if not isinstance(c, dict) or c.get("acao") not in ("marcar", "desmarcar") or not isinstance(c.get("n"), int) or not 1 <= c["n"] <= 60:
                raise ValueError("clique inválido")
            cliques.append({"acao": c["acao"], "n": c["n"], "dt": round(max(0.0, min(3600.0, real(c.get("dt"), "tempo do clique"))), 2)})
        linhas = []
        for l in (d.get("linhas") or [])[:MAX_LINHAS]:
            pts = l.get("pontos") if isinstance(l, dict) else None
            if not isinstance(pts, list) or len(pts) != 4 or any(not isinstance(v, (int, float)) or isinstance(v, bool) or v != v or abs(v) > 10 for v in pts):
                raise ValueError("linha inválida")
            linhas.append({"pontos": [round(float(v), 4) for v in pts], "cor": _cor(l.get("cor"), "#6f8fd8")})
        formato, ordem = str(d.get("formato", "")), str(d.get("ordem", "natural"))
        if formato not in F.FORMATOS or ordem not in F.ORDENS:
            raise ValueError("formato ou ordem desconhecidos")
        reg = {"id": "T" + datetime.datetime.now().strftime("%Y%m%d%H%M%S") + secrets.token_hex(2), "perfil": perfil, "criado": agora(), "nome": nome, "numeros": numeros,
               "formato": formato, "ordem": ordem, "cor_marcacao": _cor(d.get("cor_marcacao"), "#90ee90"), "cor_matriz": _cor(d.get("cor_matriz"), "#cfd6df"),
               "tamanho_numeros": str(d.get("tamanho_numeros", "M"))[:1] if str(d.get("tamanho_numeros", "M"))[:1] in "PMG" else "M",
               "cliques": cliques, "linhas": linhas, "data_alvo": _data(d.get("data_alvo")), "data_feito": _data(d.get("data_feito")),
               "descricao": str(d.get("descricao", ""))[:1000], "arquivada": False}
        with self.trava:
            ts = self._tecnicas() + [reg]
            armazem.gravar(self._arq("tecnicas.json"), {"tecnicas": ts[-3000:]})
        return {"id": reg["id"]}

    def listar_tecnicas(self, perfil):
        perfil = self._perfil_ok(perfil, gravar=False)
        return [{k: v for k, v in t.items() if k not in ("cliques", "linhas")} | {"n_cliques": len(t["cliques"]), "n_linhas": len(t["linhas"])}
                for t in reversed(self._tecnicas()) if t["perfil"] == perfil and not t["arquivada"]][:200]

    def ver_tecnica(self, perfil, tid):
        perfil = self._perfil_ok(perfil, gravar=False)
        t = next((x for x in self._tecnicas() if x["id"] == str(tid) and x["perfil"] == perfil), None)
        if not t:
            raise ValueError("técnica não encontrada")
        return t

    def arquivar_tecnica(self, perfil, tid):
        perfil = self._perfil_ok(perfil)
        with self.trava:
            ts = self._tecnicas()
            t = next((x for x in ts if x["id"] == str(tid) and x["perfil"] == perfil), None)
            if not t:
                raise ValueError("técnica não encontrada")
            t["arquivada"] = True
            armazem.gravar(self._arq("tecnicas.json"), {"tecnicas": ts})
        return True

    # ------------------------------------------------------------------ chutes selados (concursos futuros)
    def _chutes(self):
        return armazem.ler(self._arq("chutes.json"), {"chutes": []})["chutes"]

    @staticmethod
    def _impressao(c):
        base = json.dumps([c["id"], c["perfil"], c["concurso_alvo"], c["numeros"], c["selado_em"], c["sal"]], sort_keys=True)
        return hashlib.sha256(base.encode()).hexdigest()[:16].upper()

    def selar_chute(self, perfil, d):
        """chute para um concurso que AINDA NÃO saiu. Depois de selado: sem editar, sem apagar (só arquivar)."""
        perfil = self._perfil_ok(perfil)
        numeros = sorted(_numeros(d.get("numeros"), 6, MAX_NUMEROS, "Chute"))
        alvo = inteiro(d.get("concurso_alvo"), "Concurso alvo", self.res.ultimo + 1)
        if alvo <= self.res.ultimo:
            raise ValueError(f"O concurso {alvo} já saiu (último conhecido: {self.res.ultimo}). Chute só para concursos futuros; para o passado use o treino às cegas.")
        if alvo > self.res.ultimo + 30:
            raise ValueError("Escolha um concurso até 30 à frente do último conhecido.")
        formato, ordem = str(d.get("formato", "")), str(d.get("ordem", "natural"))
        if formato not in F.FORMATOS or ordem not in F.ORDENS:
            raise ValueError("Diga em qual formato e ordem você marcou.")
        estresse = inteiro(d.get("estresse"), "Estresse", 0)
        cans = str(d.get("cansaco", ""))
        if cans not in ("descansado", "normal", "cansado", "exausto"):
            raise ValueError("Diga como você está: descansado, normal, cansado ou exausto.")
        c = {"id": "C" + datetime.datetime.now().strftime("%Y%m%d%H%M%S") + secrets.token_hex(2), "perfil": perfil, "concurso_alvo": alvo, "numeros": numeros,
             "m": len(numeros), "selado_em": agora(), "sal": secrets.token_hex(8), "formato": formato, "ordem": ordem, "cansaco": cans,
             "estresse": estresse if 0 <= estresse <= 5 else 0, "nota": str(d.get("nota", ""))[:300], "nome_tecnica": str(d.get("nome_tecnica", ""))[:80],
             "data_alvo": _data(d.get("data_alvo")), "estado": "aguardando", "acertos": None, "conferido_em": None, "episodio": None, "arquivado": False}
        c["impressao"] = self._impressao(c)
        with self.trava:
            cs = self._chutes()
            if sum(1 for x in cs if x["perfil"] == perfil and x["estado"] == "aguardando") >= 300:
                raise ValueError("Há chutes demais esperando resultado; confira ou arquive alguns.")
            cs.append(c)
            armazem.gravar(self._arq("chutes.json"), {"chutes": cs})
        return {k: c[k] for k in ("id", "concurso_alvo", "numeros", "m", "selado_em", "impressao")}

    def conferir(self, perfil):
        """confere os chutes cujo concurso já saiu. Só consulta e mostra: nada se ajusta depois."""
        perfil = self._perfil_ok(perfil, gravar=False)
        novos = []
        with self.trava:
            cs = self._chutes()
            mudou = False
            for c in cs:
                if c["perfil"] != perfil or c["estado"] != "aguardando":
                    continue
                alvo = self.res.dezenas(c["concurso_alvo"])
                if alvo is None:
                    continue
                c["acertos"] = len(set(alvo) & set(c["numeros"]))
                c["resultado"] = list(alvo)
                c["estado"], c["conferido_em"] = "conferido", agora()
                novos.append(c)
                mudou = True
            if mudou:
                armazem.gravar(self._arq("chutes.json"), {"chutes": cs})
        for c in novos:                                           # grafo: a conferência é feedback do doug (origem douglas_feedback)
            self._grafo(c)
        return {"conferidos": [{k: c[k] for k in ("id", "concurso_alvo", "numeros", "acertos")} for c in novos]}

    def _grafo(self, c):
        nota = E.nota_pelo_acaso_dezenas(c["acertos"], c["m"])
        hora = int(c["selado_em"][11:13])
        faixa = "madrugada" if hora < 6 else "manha" if hora < 12 else "tarde" if hora < 18 else "noite"
        nos = [{"nome": f"treino_dezenas_m{c['m']}", "texto": f"chute de {c['m']} dezenas para o futuro", "camada": "tipos"},
               {"nome": "modo_futuro", "texto": "chute para concurso futuro (selado antes)", "camada": "tipos"},
               {"nome": f"formato_{c['formato']}", "texto": "formato de mesa: " + F.FORMATOS[c["formato"]], "camada": "formatos"},
               {"nome": f"ordem_{c['ordem']}", "texto": "ordem das dezenas: " + F.ORDENS[c["ordem"]], "camada": "ordens"},
               {"nome": f"cansaco_{c['cansaco']}", "texto": f"cansaço declarado: {c['cansaco']}", "tipo": "estado", "camada": "estados"},
               {"nome": f"hora_{faixa}", "texto": f"horário: {faixa}", "tipo": "estado", "camada": "estados"}]
        entrada = f"laboratorio chute {c['id']} concurso {c['concurso_alvo']} m={c['m']} acertos={c['acertos']}"
        for fio in (self.gep, self.gep_treino):
            ep = self._pedir(fio, {"acao": "episodio", "origem": "uso_programa", "nos": nos, "entrada": entrada})
            if ep:
                self._pedir(fio, {"acao": "feedback", "episodio": ep["episodio"], "nota": nota, "origem": "douglas_feedback",
                                  "texto": f"conferido: {c['acertos']} acertos (esperado {E.esperado_jogo(c['m']):.2f})"})

    def lista_chutes(self, perfil):
        perfil = self._perfil_ok(perfil, gravar=False)
        out = []
        for c in reversed(self._chutes()):
            if c["perfil"] == perfil and not c["arquivado"]:
                x = {k: c[k] for k in ("id", "concurso_alvo", "numeros", "m", "selado_em", "impressao", "estado", "acertos", "formato", "ordem", "nome_tecnica", "nota")}
                x["esperado"] = round(E.esperado_jogo(c["m"]), 2)
                x["resultado"] = c.get("resultado") if c["estado"] == "conferido" else None
                out.append(x)
        return out[:300]

    def arquivar_chute(self, perfil, cid):
        """a única coisa que se pode fazer com um chute selado: tirar da lista (continua contando na precisão)."""
        perfil = self._perfil_ok(perfil)
        with self.trava:
            cs = self._chutes()
            c = next((x for x in cs if x["id"] == str(cid) and x["perfil"] == perfil), None)
            if not c:
                raise ValueError("chute não encontrado")
            c["arquivado"] = True
            armazem.gravar(self._arq("chutes.json"), {"chutes": cs})
        return True

    def editar_chute(self, *a, **k):
        raise ValueError("Chute selado não se edita nem se apaga. Só dá para arquivar.")

    apagar_chute = editar_chute

    def series_futuro(self, perfil):
        """uma série por m, só chutes já conferidos; nunca somada ao treino às cegas nem ao sorteio do programa."""
        series = {}
        for c in self._chutes():
            if c["perfil"] != perfil or c["estado"] != "conferido":
                continue
            s = series.setdefault(c["m"], {"m": c["m"], "n": 0, "acertos": 0, "por_jogo": []})
            s["n"] += 1
            s["acertos"] += c["acertos"]
            s["por_jogo"].append(c["acertos"])
        return series
