; Installateur de « Batcave » (Inno Setup 6 ou 7).
;   iscc /DVersion=1.3.0 packaging\installateur.iss
; Emballe dist\Batcave\ (construit par PyInstaller) dans
; dist\Batcave-Setup.exe. Installation pour l'utilisateur seul, sans droits
; administrateur ; les données restent dans %APPDATA%\Mes outils (jamais
; effacées, même à la désinstallation, pour ne pas perdre les réglages).

#ifndef Version
  #define Version "0.0.0"
#endif

[Setup]
AppId={{6E1F2B7A-4C3D-4E8B-9A51-2F7C0D9B3E64}
AppName=Batcave
AppVersion={#Version}
AppVerName=Batcave {#Version}
AppPublisher=EvyStevenSOMDA
AppPublisherURL=https://github.com/rarianaAina/mes-outils
AppSupportURL=https://github.com/rarianaAina/mes-outils/issues
AppUpdatesURL=https://github.com/rarianaAina/mes-outils/releases
VersionInfoVersion={#Version}
DefaultDirName={localappdata}\Programs\Batcave
DisableProgramGroupPage=yes
DisableDirPage=auto
PrivilegesRequired=lowest
OutputDir=..\dist
OutputBaseFilename=Batcave-Setup
SetupIconFile=..\outil\mes_outils.ico
UninstallDisplayIcon={app}\Batcave.exe
UninstallDisplayName=Batcave
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
; La bulle tient ce verrou tant qu'elle tourne : l'installateur demande de
; la fermer avant de remplacer le programme.
AppMutex=MesOutils.Bulle
CloseApplications=yes
ShowLanguageDialog=auto
LicenseFile=..\LICENSE

[Languages]
Name: "fr"; MessagesFile: "compiler:Languages\French.isl"
Name: "en"; MessagesFile: "compiler:Default.isl"

[CustomMessages]
fr.Demarrage=Lancer Batcave au démarrage de Windows
en.Demarrage=Start Batcave when Windows starts
fr.Options=Options :
en.Options=Options:

[Tasks]
Name: "bureau"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:Options}"
Name: "demarrage"; Description: "{cm:Demarrage}"; GroupDescription: "{cm:Options}"

[InstallDelete]
; Mise à jour : les fichiers de l'ancienne version disparaissent d'abord.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "..\dist\Batcave\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{userprograms}\Batcave"; Filename: "{app}\Batcave.exe"
Name: "{userdesktop}\Batcave"; Filename: "{app}\Batcave.exe"; Tasks: bureau
Name: "{userstartup}\Batcave"; Filename: "{app}\Batcave.exe"; Tasks: demarrage

[UninstallDelete]
; Raccourcis éventuellement créés plus tard depuis l'onglet Réglages.
Type: files; Name: "{userdesktop}\Batcave.lnk"
Type: files; Name: "{userstartup}\Batcave.lnk"

[Run]
Filename: "{app}\Batcave.exe"; Description: "{cm:LaunchProgram,Batcave}"; Flags: nowait postinstall skipifsilent
; Mise à jour lancée par Batcave lui-même (/RELANCER) : il redémarre seul.
Filename: "{app}\Batcave.exe"; Flags: nowait; Check: RelancerDemande

[Code]
function RelancerDemande(): Boolean;
var
  I: Integer;
begin
  Result := False;
  for I := 1 to ParamCount do
    if CompareText(ParamStr(I), '/RELANCER') = 0 then
      Result := True;
end;
