#define AppName "Laboratório Esotérico"
#define AppVersion "1.6.0-rc10"
#define AppExeName "LaboratorioEsoterico.exe"
[Setup]
AppId={{0FB9D2F4-CFA5-4CD8-A058-216A8A1D3C99}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher=Douglas Corrêa Cavasso
DefaultDirName={localappdata}\Programs\LaboratorioEsoterico
DefaultGroupName={#AppName}
PrivilegesRequired=lowest
MinVersion=10.0.17763
ArchitecturesAllowed=x64os
ArchitecturesInstallIn64BitMode=x64os
OutputDir=..\dist
OutputBaseFilename=LaboratorioEsoterico-Setup-win-x64
SetupIconFile=..\assets\laboratorio.ico
UninstallDisplayIcon={app}\{#AppExeName}
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
SetupLogging=yes
ExtraDiskSpaceRequired=536870912
CloseApplications=yes
RestartApplications=no
DisableProgramGroupPage=yes
[Languages]
Name: "brazilianportuguese"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"
[Tasks]
Name: "desktopicon"; Description: "Criar atalho na área de trabalho"; Flags: checkedonce
[Files]
Source: "..\dist\LaboratorioEsoterico\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "deps\MicrosoftEdgeWebview2Setup.exe"; Flags: dontcopy
Source: "deps\MicrosoftEdgeWebView2RuntimeInstallerX64.exe"; Flags: dontcopy
[Icons]
Name: "{group}\{#AppName}"; Filename: "{app}\{#AppExeName}"; AppUserModelID: "LaboratorioEsoterico.Desktop"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\{#AppExeName}"; Tasks: desktopicon; AppUserModelID: "LaboratorioEsoterico.Desktop"
[Run]
Filename: "{app}\{#AppExeName}"; Description: "Abrir {#AppName}"; Flags: nowait postinstall skipifsilent
[Code]
function TemWebView2: Boolean;
var V: String;
begin
  Result := (RegQueryStringValue(HKLM32, 'SOFTWARE\Microsoft\EdgeUpdate\Clients\{F3017226-FE2A-4295-8BDF-00C3A9A7E4C5}', 'pv', V) and (V <> '') and (V <> '0.0.0.0')) or
    (RegQueryStringValue(HKCU, 'SOFTWARE\Microsoft\EdgeUpdate\Clients\{F3017226-FE2A-4295-8BDF-00C3A9A7E4C5}', 'pv', V) and (V <> '') and (V <> '0.0.0.0'));
end;
function ExecutarRuntime(Nome: String): Boolean;
var Code: Integer;
begin
  Code := -1;
  ExtractTemporaryFile(Nome);
  if Exec(ExpandConstant('{tmp}\') + Nome, '/silent /install', '', SW_HIDE, ewWaitUntilTerminated, Code) then
    Log(Nome + ' exit code: ' + IntToStr(Code))
  else
    Log(Nome + ' failed to start: ' + IntToStr(Code));
  Result := TemWebView2;
end;

function PrepareToInstall(var NeedsRestart: Boolean): String;
begin
  Result := '';
  if TemWebView2 then begin
    Log('Existing WebView2 detected.');
    exit;
  end;
  if ExecutarRuntime('MicrosoftEdgeWebView2RuntimeInstallerX64.exe') then exit;
  Log('Offline runtime failed; trying signed bundled bootstrapper.');
  if ExecutarRuntime('MicrosoftEdgeWebview2Setup.exe') then exit;
  Result := 'WebView2: offline and online recovery failed. See Setup log. Existing application files were not modified.';
end;
