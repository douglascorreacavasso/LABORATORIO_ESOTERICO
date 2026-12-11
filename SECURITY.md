# Segurança e privacidade

O servidor desktop escuta localhost. O acesso LAN é opcional, com PIN temporário, sessão por perfil e limitação de tentativas. Não publique a porta na internet: HTTP local não criptografa tráfego. A seleção de perfil no desktop pressupõe confiança no usuário Windows; não é autenticação individual. Ocultar uma frase na biblioteca protege sua exibição pela interface/API, não criptografa arquivos locais e não impede inferência visual do sigilo. O histórico móvel salva resumos; a proteção física do aparelho e as configurações do navegador são responsabilidade do usuário. Não envie bases pessoais, backups ou chaves ao repositório. Relate falhas ao responsável pelo projeto em canal privado. Não se afirma que a aplicação seja livre de vulnerabilidades.


## V1.2
Sessões móveis expiram após 30 minutos sem atividade ou 8 horas absolutas; logout revoga o token no servidor. Cinco falhas por IP ou 30 globais em cinco minutos bloqueiam novas autenticações até a janela expirar. A sessão de rede é HTTP sem TLS: use apenas rede confiável. O histórico local persiste após logout e pode ser apagado pelo usuário. As travas de armazenamento são locais ao processo, não coordenam escritores externos.
