"""Sessões temporárias e revogáveis. O chamador serializa operações com a trava de autenticação."""
import secrets
import hmac

class Sessoes:
    def __init__(self, idle=1800, absoluto=28800, maximo=32):
        self.idle=idle; self.absoluto=absoluto; self.maximo=maximo
        self.tokens={}; self.tentativas={}; self.pin=None; self.globais=[]
    def reset(self,pin=None):
        self.tokens.clear(); self.tentativas.clear(); self.globais.clear(); self.pin=pin
    def limpar(self,agora):
        for token,(inicio,ultimo) in list(self.tokens.items()):
            if agora-inicio>=self.absoluto or agora-ultimo>=self.idle: self.tokens.pop(token,None)
        self.tentativas={ip:[t for t in ts if agora-t<300] for ip,ts in self.tentativas.items() if any(agora-t<300 for t in ts)}
        self.globais=[t for t in self.globais if agora-t<300]
    def autenticar(self,pin,ip,agora):
        self.limpar(agora)
        if self.pin is None: return 403,None
        if len(self.tentativas.get(ip,[]))>=5 or len(self.globais)>=30: return 429,None
        if not hmac.compare_digest(pin.encode(),self.pin.encode()):
            self.tentativas.setdefault(ip,[]).append(agora);self.globais.append(agora);return 403,None
        if len(self.tokens)>=self.maximo: return 429,None
        token=secrets.token_urlsafe(32);self.tokens[token]=(agora,agora);self.tentativas.pop(ip,None);return 200,token
    def validar(self,token,agora):
        self.limpar(agora)
        if token not in self.tokens:return False
        inicio,_=self.tokens[token];self.tokens[token]=(inicio,agora);return True
    def revogar(self,token): self.tokens.pop(token,None)
