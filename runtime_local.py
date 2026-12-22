"""Runtime autônomo: HTTP local para WebView, acesso móvel explícito por PIN."""
import hashlib, hmac, json, mimetypes, os, secrets, shutil, sys, threading, time, logging, ipaddress, html
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from socketserver import TCPServer
from urllib.parse import urlsplit, parse_qs

from lab.entrada_http import decodificar
from lab.sessoes_mobile import Sessoes

log = logging.getLogger('laboratorio')
class ServidorLocal(ThreadingHTTPServer):
    """O padrão pergunta o nome da máquina ao DNS ao abrir a porta; no macOS isso trava por vários segundos."""
    def server_bind(self):
        TCPServer.server_bind(self); self.server_name,self.server_port=self.server_address[:2]

class FioGEP:
    """Adaptador opcional; sem contrato GEP instalado, não simula aprendizagem."""
    def __init__(self, nome, versao):
        self.nome=nome; self.ok=False; self.erro='GEP externo não configurado'; self.caminho=''
    def start(self): pass
    def pedir(self, pedido): return None

def preparar_saida_sem_console(nome):
    root=Path(os.environ.get('LAB_HOME') or Path(os.getenv('LOCALAPPDATA',str(Path.home()/'.local/share')))/'LaboratorioEsoterico')
    root.mkdir(parents=True,exist_ok=True)
    logging.basicConfig(filename=root/'runtime.log',level=logging.INFO,format='%(asctime)s %(levelname)s %(message)s')

def ja_aberto(porta,nome):
    import urllib.request
    try:
        with urllib.request.urlopen(f'http://127.0.0.1:{porta}/health',timeout=.5) as r: return json.load(r).get('programa')==nome
    except Exception: return False

def janela_edge(url,nome):
    # Não abrir navegador externo. Segunda execução informa a janela existente.
    if os.name=='nt':
        import ctypes
        ctypes.windll.user32.MessageBoxW(None,'O Laboratório já está aberto. Use a janela existente.','Laboratório Esotérico',0x40)

class Programa:
    def __init__(self,nome,titulo,raiz,porta,versao=''):
        self.nome=nome; self.titulo=titulo; self.raiz=Path(raiz); self.porta=porta; self.versao=versao
        base=Path(os.environ.get('LAB_HOME') or Path(os.getenv('LOCALAPPDATA',str(Path.home()/'.local/share')))/'LaboratorioEsoterico')
        self.dados=str(Path(os.getenv('LAB_DADOS',str(base/'DADOS')))); self.saida=str(Path(os.getenv('LAB_SAIDA',str(base/'SAIDA'))))
        Path(self.dados).mkdir(parents=True,exist_ok=True); Path(self.saida).mkdir(parents=True,exist_ok=True)
        for f in (self.raiz/'DADOS').glob('*'):
            if f.name in ('mega_resultados.csv','mega_resultados.origem.json','datas_concursos.json','ultima_conferencia_mcr.json') and not (Path(self.dados)/f.name).exists(): shutil.copy2(f,self.dados)
        self.gep=FioGEP(nome,versao); self.gep.start(); self._api_lock=threading.RLock(); self._remoto=threading.local(); self._mobile=None; self._pin=None; self._perfil_celular='doug'; self._sessoes=Sessoes(); self._auth_lock=threading.RLock(); self._local_token=secrets.token_urlsafe(32)
    def api(self,rota,d): raise ValueError('Rota desconhecida')
    def _handler(self,mobile=False):
        p=self
        class Handler(BaseHTTPRequestHandler):
            def setup(self):
                super().setup(); self.connection.settimeout(15)
            def log_message(self,*args): pass
            def _send(self,status,body,typ='application/json; charset=utf-8',headers=None):
                if not isinstance(body,bytes): body=json.dumps(body,ensure_ascii=False,allow_nan=False).encode()
                self.send_response(status); self.send_header('Content-Type',typ); self.send_header('Content-Length',str(len(body))); self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff'); self.send_header('Referrer-Policy','no-referrer'); self.send_header('X-Frame-Options','DENY'); self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; object-src 'none'; frame-ancestors 'none'; base-uri 'none'")
                for k,v in (headers or {}).items(): self.send_header(k,v)
                self.end_headers(); self.wfile.write(body)
            def _allowed(self):
                host=self.headers.get('Host',''); origin=self.headers.get('Origin')
                from lab.rede_local import ips_da_rede
                valid={f'127.0.0.1:{p.porta}',f'localhost:{p.porta}'} if not mobile else {f'{ip}:{self.server.server_port}' for ip in ips_da_rede()} | {f'127.0.0.1:{self.server.server_port}',f'localhost:{self.server.server_port}'}
                if mobile:
                    local=ipaddress.ip_address(self.connection.getsockname()[0])
                    if not ipaddress.ip_address(self.client_address[0]).is_private: return False
                    if local.is_private: valid.add(f'{local}:{self.server.server_port}')
                return host in valid and (not origin or origin=='http://'+host)
            def _auth(self):
                if not mobile: return True
                from http.cookies import SimpleCookie
                try:
                    c=SimpleCookie(self.headers.get('Cookie','')); token=c['lab_mobile'].value
                    with p._auth_lock: return p._sessoes.validar(token,time.monotonic())
                except Exception: return False
            def _login(self,err='',status=200):
                body=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Laboratório · PIN</title><link rel="stylesheet" href="/login.css"></head><body><main><label for="loginIdioma">Idioma / Language</label><select id="loginIdioma"><option value="pt-BR">Português</option><option value="en">English</option></select><img src="/icon.svg" alt=""><h1 id="login-title">Laboratório Esotérico</h1><p id="login-info">Digite o PIN de seis números exibido no botão Celular do computador. Mantenha o PC ligado e use a mesma rede Wi-Fi privada.</p><p role="alert" id="login-error">{html.escape(err)}</p><form method="post" action="/entrar"><label for="pin" id="login-label">PIN do computador</label><input id="pin" name="pin" inputmode="numeric" pattern="[0-9]{{6}}" maxlength="6" minlength="6" required autocomplete="off"><button id="login-button">Conectar ao laboratório</button></form><small id="login-warning">Não compartilhe seu PIN.</small></main><script src="/login.js"></script></body></html>'''
                return self._send(status,body.encode(),'text/html; charset=utf-8')
            def do_GET(self):
                if not self._allowed(): return self._send(403,{'erro':'Origem não autorizada'})
                path=urlsplit(self.path).path
                if path in ('/health','/api/ping') and not mobile: return self._send(200,{'programa':p.nome,'versao':p.versao})
                if not self._auth() and path not in ('/login.css','/login.js','/icon.svg'):
                    if path=='/entrar': return self._login()
                    if path in ('/','/index.html'): return self._send(302,b'','text/plain',{'Location':'/entrar'})
                    return self._send(401,{'erro':'PIN necessário'})
                if mobile and path=='/entrar': return self._send(302,b'','text/plain',{'Location':'/'})
                if mobile and path.startswith(('/saida/','/ref/')): return self._send(403,{'erro':'Somente PC'})
                if path=='/': path='/index.html'
                # Só conteúdo estático da interface; não expõe DADOS nem código.
                from urllib.parse import unquote
                root=(p.raiz/'web').resolve(); relativo=unquote(path).lstrip('/')
                if not mobile and path.startswith('/saida/'):
                    root=Path(p.saida).resolve(); relativo=unquote(path[len('/saida/'):])
                elif not mobile and path.startswith('/ref/'):
                    root=(p.raiz/'docs').resolve(); relativo=unquote(path[len('/ref/'):])
                f=(root/relativo).resolve()
                if not f.is_relative_to(root) or not f.is_file(): return self._send(404,{'erro':'Arquivo não encontrado'})
                tipo={'.js':'text/javascript','.css':'text/css','.html':'text/html','.json':'application/json','.svg':'image/svg+xml','.ico':'image/x-icon'}.get(f.suffix.lower()) or mimetypes.guess_type(f.name)[0] or 'application/octet-stream'
                if tipo.startswith('text/') or tipo in ('application/javascript','application/json','image/svg+xml'):
                    tipo += '; charset=utf-8'
                return self._send(200,f.read_bytes(),tipo)
            def do_POST(self):
                if not self._allowed() or self.headers.get('Sec-Fetch-Site') in ('cross-site','same-site'): return self._send(403,{'erro':'Origem não autorizada'})
                if self.headers.get('Transfer-Encoding') or len(self.headers.get_all('Content-Length',[]))!=1: return self._send(400,{'erro':'Enquadramento inválido'})
                try: n=int(self.headers.get('Content-Length','0'))
                except ValueError: return self._send(400,{'erro':'Tamanho inválido'})
                if not 0<n<=2*1024*1024: return self._send(413,{'erro':'Pedido fora do limite'})
                self.connection.settimeout(15)
                try: raw=self.rfile.read(n)
                except OSError: return self._send(400,{'erro':'Pedido incompleto'})
                if len(raw)!=n: return self._send(400,{'erro':'Pedido incompleto'})
                path=urlsplit(self.path).path
                if mobile and path in ('/pin','/entrar'):
                    if self.headers.get_content_type()!='application/x-www-form-urlencoded': return self._send(415,{'erro':'Formulário obrigatório'})
                    if len(raw)>512: return self._send(413,{'erro':'PIN inválido'})
                    try: pin=parse_qs(raw.decode('utf-8','replace'),max_num_fields=8).get('pin',[''])[0]
                    except ValueError: return self._send(400,{'erro':'Formulário inválido'})
                    with p._auth_lock:
                        status,token=p._sessoes.autenticar(pin,self.client_address[0],time.monotonic())
                    if not token: return self._login('PIN incorreto ou limite temporário de acesso.',status)
                    return self._send(302,b'','text/plain',{'Location':'/','Set-Cookie':f'lab_mobile={token}; HttpOnly; SameSite=Strict; Path=/; Max-Age=28800'})
                if mobile and path=='/sair':
                    from http.cookies import SimpleCookie
                    try:
                        token=SimpleCookie(self.headers.get('Cookie',''))['lab_mobile'].value
                        with p._auth_lock: p._sessoes.revogar(token)
                    except Exception: pass
                    return self._send(200,{'ok':True},headers={'Set-Cookie':'lab_mobile=; Max-Age=0; HttpOnly; SameSite=Strict; Path=/'})
                if not self._auth(): return self._send(401,{'erro':'PIN necessário'})
                if path!='/api/lab': return self._send(403 if mobile else 404,{'erro':'Rota não autorizada'})
                if self.headers.get_content_type()!='application/json': return self._send(415,{'erro':'JSON obrigatório'})
                try:
                    d=decodificar(raw)
                    p._remoto.fora=mobile
                    with p._api_lock:
                        if not self._auth(): return self._send(401,{'erro':'Sessão encerrada'})
                        r=p.api(path,d)
                    return self._send(200,r)
                except PermissionError as e: return self._send(403,{'erro':str(e)})
                except (ValueError,TypeError,KeyError) as e: return self._send(400,{'erro':str(e)[:300]})
                except Exception:
                    log.exception('Falha da API'); return self._send(500,{'erro':'Falha interna. Consulte runtime.log no PC.'})
        return Handler
    def criar_servidor(self): return ServidorLocal(('127.0.0.1',self.porta),self._handler())
    def ligar_celular(self, perfil="doug"):
        if self._mobile:
            if perfil!=self._perfil_celular: raise ValueError('Desligue o acesso atual antes de trocar de perfil.')
            return
        self._perfil_celular=perfil
        port=int(os.getenv('CELULAR_PORTA',str(self.porta+1000)))
        self._pin=f'{secrets.randbelow(1000000):06d}'
        with self._auth_lock: self._sessoes.reset(self._pin)
        try: self._mobile=ServidorLocal(('0.0.0.0',port),self._handler(True))
        except OSError as e:
            self._pin=None
            with self._auth_lock: self._sessoes.reset()
            raise ValueError(f'Porta móvel {port} indisponível. Feche outra instância ou altere CELULAR_PORTA.') from e
        port=self._mobile.server_port
        threading.Thread(target=self._mobile.serve_forever,daemon=True).start()
        from lab.rede_local import ips_da_rede
        (Path(self.dados)/'CELULAR_ENDERECO.txt').write_text('\n'.join(f'http://{ip}:{port}/' for ip in ips_da_rede())+'\nPIN disponível somente na janela do PC.',encoding='utf-8')
    def desligar_celular(self):
        with self._auth_lock: self._sessoes.reset(); self._pin=None
        if self._mobile: self._mobile.shutdown(); self._mobile.server_close(); self._mobile=None
    def rodar(self,sem_janela=False,verificar_janela=None):
        srv=self.criar_servidor()
        if '--celular' in sys.argv or os.getenv('PROGRAMA_CELULAR')=='1': self.ligar_celular()
        if sem_janela:
            try: srv.serve_forever()
            finally: self.desligar_celular(); srv.server_close()
            return
        threading.Thread(target=srv.serve_forever,daemon=True).start()
        try:
            import webview
            if os.name=='nt':
                import ctypes
                ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID('LaboratorioEsoterico.Desktop')
            win=webview.create_window(self.titulo,f'http://127.0.0.1:{self.porta}/',width=1360,height=860,min_size=(720,480))
            if os.name=='nt':
                def aplicar_icone(*_):
                    import ctypes
                    u=ctypes.windll.user32
                    u.FindWindowW.restype=ctypes.c_void_p; u.LoadImageW.restype=ctypes.c_void_p
                    hwnd=u.FindWindowW(None,self.titulo)
                    ico=str(self.raiz/'assets'/'laboratorio.ico')
                    if hwnd:
                        u.SendMessageW.argtypes=[ctypes.c_void_p,ctypes.c_uint,ctypes.c_size_t,ctypes.c_void_p]
                        for tamanho,tipo in ((16,0),(32,1)):
                            h=u.LoadImageW(None,ico,1,tamanho,tamanho,0x10)
                            if h: u.SendMessageW(hwnd,0x80,tipo,h)
                win.events.shown += aplicar_icone
            if verificar_janela is not None:
                webview.start(verificar_janela, (win,), gui='edgechromium' if os.name=='nt' else None, private_mode=True)
            else:
                webview.start(gui='edgechromium' if os.name=='nt' else None,private_mode=False)
        except Exception:
            log.exception('Falha na janela desktop')
            raise
        finally: self.desligar_celular(); srv.shutdown(); srv.server_close()
