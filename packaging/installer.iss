; Inno Setup Script for Plumbing Design Pro v1.0.0 (Windows 10/11 64-bit)
[Setup]
AppName=Plumbing Design Pro
AppVersion=1.0.0
AppPublisher=Plumbing Design Pro
DefaultDirName={autopf}\PlumbingDesignPro
DefaultGroupName=Plumbing Design Pro
OutputDir=..\dist_installer
OutputBaseFilename=PlumbingDesignPro_Setup
Compression=lzma2/max
SolidCompression=yes
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
PrivilegesRequired=lowest

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "arabic"; MessagesFile: "compiler:Languages\Arabic.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
Source: "..\dist_latest\PlumbingDesignPro\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\Plumbing Design Pro"; Filename: "{app}\PlumbingDesignPro.exe"
Name: "{autodesktop}\Plumbing Design Pro"; Filename: "{app}\PlumbingDesignPro.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\PlumbingDesignPro.exe"; Description: "{cm:LaunchProgram,Plumbing Design Pro}"; Flags: nowait postinstall skipifsilent
