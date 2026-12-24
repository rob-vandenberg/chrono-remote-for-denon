; SPDX-License-Identifier: AGPL-3.0-only
;
; Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
; Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>
;
; --- Version ------------------------------------------------------------
; chrono-remote-for-denon.iss 3.0.58
;
; --- Version history ----------------------------------------------------
; v3.0.58: Initial release
;
; What the Windows setup holds. Everything it needs is handed to it by build.bat, so no path of any machine is
; written down here.

#ifndef ChronoVersion
  #error Run this through build.bat, which works out the version
#endif
#ifndef RuntimeInstaller
  #error Run this through build.bat, which finds the C++ runtime
#endif

; The version of the compiler's own runtime library, read when the setup is made, so the setup knows what "older"
; means on the machine it installs on.
#define RuntimeMajor 0
#define RuntimeMinor 0
#define RuntimeRevision 0
#define RuntimeBuild 0
#define RuntimeVersion ParseVersion(RuntimeLibrary, RuntimeMajor, RuntimeMinor, RuntimeRevision, RuntimeBuild)
#if RuntimeVersion == ""
  #error The version of the C++ runtime library cannot be read
#endif

[Setup]
; Never changed: Windows knows an update and the uninstaller by it.
AppId={{C630D370-2B14-4446-9F22-83F156D90413}
AppName=Chrono Remote for Denon
AppVersion={#ChronoVersion}
AppVerName=Chrono Remote for Denon {#ChronoVersion}
AppPublisher=Rob Vandenberg
VersionInfoVersion={#ChronoVersion}
DefaultDirName={autopf}\Chrono Remote for Denon
DefaultGroupName=Chrono Remote for Denon
DisableProgramGroupPage=yes
LicenseFile={#ProjectRoot}\LICENSE
OutputDir={#OutDir}
OutputBaseFilename=chrono-remote-for-denon-{#ChronoVersion}-x64-setup
SetupIconFile={#ProjectRoot}\packaging\icons\chrono-remote-for-denon.ico
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
ArchitecturesInstallIn64BitMode=x64compatible
ArchitecturesAllowed=x64compatible
UninstallDisplayIcon={app}\chrono-remote-for-denon.exe
UninstallDisplayName=Chrono Remote for Denon
; All users or just me: Inno's own page asks.
PrivilegesRequiredOverridesAllowed=dialog
; A running Chrono Remote for Denon is closed before its files are replaced.
CloseApplications=yes

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the desktop"; GroupDescription: "Shortcuts:"; Flags: unchecked

[Files]
; The program and everything windeployqt put beside it, the licences among it. Not its copy of Microsoft's runtime
; installer: that one is below.
Source: "{#Staging}\*"; DestDir: "{app}"; Excludes: "vc_redist.x64.exe"; Flags: ignoreversion recursesubdirs createallsubdirs
; What the program reads while it runs: its icons, the drawings of the receivers, its fonts and the licence.
Source: "{#ProjectRoot}\art\*.svg"; DestDir: "{app}\art"; Flags: ignoreversion
Source: "{#ProjectRoot}\art\icons-dark\*.svg"; DestDir: "{app}\art\icons-dark"; Flags: ignoreversion
Source: "{#ProjectRoot}\art\icons-light\*.svg"; DestDir: "{app}\art\icons-light"; Flags: ignoreversion
Source: "{#ProjectRoot}\art\models\*.svg"; DestDir: "{app}\art\models"; Flags: ignoreversion
Source: "{#ProjectRoot}\fonts\*"; DestDir: "{app}\fonts"; Flags: ignoreversion
Source: "{#ProjectRoot}\fonts\OFL.txt"; DestDir: "{app}\licences\noto-fonts"; Flags: ignoreversion
Source: "{#ProjectRoot}\LICENSE"; DestDir: "{app}"; Flags: ignoreversion
; Microsoft's own installer of the C++ runtime, run by the code below only where it is needed.
Source: "{#RuntimeInstaller}"; DestName: "vc_redist.x64.exe"; Flags: dontcopy

[Icons]
Name: "{autoprograms}\Chrono Remote for Denon"; Filename: "{app}\chrono-remote-for-denon.exe"
Name: "{autodesktop}\Chrono Remote for Denon"; Filename: "{app}\chrono-remote-for-denon.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\chrono-remote-for-denon.exe"; Description: "Start Chrono Remote for Denon"; Flags: nowait postinstall skipifsilent

[Code]
// The program needs Microsoft's C++ runtime of the version it was built with, or a newer one; against an older one
// it crashes as it starts, without a word. So the setup looks at the runtime's libraries in the system folder and,
// where one is missing or older, runs Microsoft's installer silently.

var
  ARestartIsNeeded: Boolean;

// Microsoft's installer ends with 3010 or 1641 when the runtime is in use: Windows must restart.
function NeedRestart(): Boolean;
begin
  Result := ARestartIsNeeded;
end;

function TheVersionOf(const Name: String; var Major, Minor, Revision, Build: Cardinal): Boolean;
var
  High, Low: Cardinal;
begin
  Result := GetVersionNumbers(ExpandConstant('{sys}\') + Name, High, Low);
  if Result then
  begin
    Major := High shr 16;
    Minor := High and $FFFF;
    Revision := Low shr 16;
    Build := Low and $FFFF;
  end;
end;

function OlderThanNeeded(Major, Minor, Revision, Build: Cardinal): Boolean;
begin
  if Major <> {#RuntimeMajor} then
    Result := Major < {#RuntimeMajor}
  else if Minor <> {#RuntimeMinor} then
    Result := Minor < {#RuntimeMinor}
  else if Revision <> {#RuntimeRevision} then
    Result := Revision < {#RuntimeRevision}
  else
    Result := Build < {#RuntimeBuild};
end;

function MissingOrOlder(const Name: String): Boolean;
var
  Major, Minor, Revision, Build: Cardinal;
begin
  if not TheVersionOf(Name, Major, Minor, Revision, Build) then
    Result := True
  else
    Result := OlderThanNeeded(Major, Minor, Revision, Build);
end;

function TheRuntimeIsMissingOrOlder: Boolean;
begin
  Result := MissingOrOlder('msvcp140.dll') or MissingOrOlder('vcruntime140.dll')
            or MissingOrOlder('vcruntime140_1.dll');
end;

// "Start at login" (the program's own Run value) would name a removed program after uninstalling: it goes too.
procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
begin
  if CurUninstallStep = usPostUninstall then
    RegDeleteValue(HKEY_CURRENT_USER, 'Software\Microsoft\Windows\CurrentVersion\Run', 'Chrono Remote for Denon');
end;

procedure CurStepChanged(CurStep: TSetupStep);
var
  Installer: String;
  Ran: Boolean;
  ExitCode: Integer;
begin
  if CurStep <> ssPostInstall then
    exit;
  if not TheRuntimeIsMissingOrOlder then
  begin
    Log('The C++ runtime on this machine is {#RuntimeVersion} or newer: nothing to install.');
    exit;
  end;

  Log('The C++ runtime on this machine is missing or older than {#RuntimeVersion}: installing it.');
  WizardForm.StatusLabel.Caption := 'Installing Microsoft''s C++ runtime...';
  ExtractTemporaryFile('vc_redist.x64.exe');
  Installer := ExpandConstant('{tmp}\vc_redist.x64.exe');

  // The runtime belongs to the whole machine, so its installer needs an administrator.
  if IsAdmin then
    Ran := Exec(Installer, '/install /quiet /norestart', '', SW_HIDE, ewWaitUntilTerminated, ExitCode)
  else
    Ran := ShellExec('runas', Installer, '/install /quiet /norestart', '', SW_HIDE, ewWaitUntilTerminated, ExitCode);
  Log(Format('The C++ runtime installer ran: %d, with %d.', [Ord(Ran), ExitCode]));
  if Ran and ((ExitCode = 3010) or (ExitCode = 1641)) then
  begin
    ARestartIsNeeded := True;
    exit;
  end;

  // What counts is what the machine holds afterwards.
  if TheRuntimeIsMissingOrOlder then
  begin
    Log('The C++ runtime is still missing or older after its installer ran.');
    if not WizardSilent then
      MsgBox('Microsoft''s C++ runtime could not be installed, and Chrono Remote for Denon needs it to start.' + #13#10#13#10
             + 'Install the "Microsoft Visual C++ Redistributable" (x64) from Microsoft, then start Chrono Remote for Denon.',
             mbError, MB_OK);
  end;
end;
