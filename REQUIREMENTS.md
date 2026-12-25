# Requirements of Chrono Remote for Denon

What the program must do. It continues an earlier program of the same maker, Denon Remote, under a name of its own.

## 1. Purpose

1. Chrono Remote for Denon is a remote control for Denon AV receivers that lives in the system tray of the desktop.
2. It talks to the receiver over the network with the Denon control protocol (TCP port 23), and reads the model, the
   MAC address and the zones from the receiver's web interface (port 8080, `Deviceinfo.xml`).
3. Everything the remote shows (the inputs in use and their names, the zones, the sound modes, the volume limit) comes
   from the receiver itself; nothing is typed in by the user.

## 2. Finding the receiver

1. Without an address, the app finds the receiver on the local network by itself (SSDP) and keeps looking while it is
   offline, so a new DHCP address is picked up without the user doing anything.
2. Once a receiver is known, the app remembers its MAC address and only follows that receiver, never another Denon on
   the same network.
3. The user can type an IP address or host name (tray menu "Receiver address…", or the gear in the remote's zone bar);
   that choice replaces the remembered receiver.
4. `--host` on the command line pins the address; `--port` sets the port; `--show` opens the remote at startup.
5. When the link is lost the app says so ("Not connected"), reconnects by itself and restores the state.

## 3. The tray icon

1. Left click shows or hides the remote. Middle click toggles mute. Right click opens the quick menu.
2. The tooltip carries the state (model, input, volume or "muted", sound mode).
3. The quick menu holds: Show remote, Power, Mute, the inputs, Sound mode (the receiver's list and the mode groups),
   Quick Select 1–4, Display dimmer, Start at login, Receiver address…, About…, Quit.
4. The tray shows `art/chrono-remote-for-denon-tray-dark.svg` in a dark theme and `art/chrono-remote-for-denon-tray-light.svg` in a light
   one (on Windows the theme of the taskbar), and changes when the theme does.

## 4. The remote window

1. A home page with the receiver's model, the current input, the sound mode (the lit line of the mode list), power, the
   volume and mute (behind the speaker button), the inputs as tiles with the receiver's own names, the menu keys
   (arrows, Enter, Back), Refresh status and the Setup menu.
2. A second page with all zones, all inputs and the sound modes.
3. Volume: a slider that jumps to where the track is clicked, moves one whole step per wheel notch, shows half steps,
   and sends a drag in throttled steps ending on the final value. It shows dB when the receiver uses dB. The volume
   limit comes from the receiver.
4. Sound modes: Movie, Music, Game, Pure (Pure Direct), and the receiver's full list for the current input as plain
   lines right of the arrow cross, one per line, no drop-down: a click selects that mode; the other modes are light
   grey, the active one is white with a small white dot in front (in the light theme: mid grey, and black with a black
   dot) (and scrolled into view); a longer list scrolls with the wheel. A mode is reached by a direct command where the
   receiver accepts one, otherwise by stepping.
5. Zones: Zone 2, when the receiver has it, with its own power, input and volume; switching it off leaves the main
   zone on.
6. Esc closes the volume flyout; clicks elsewhere close it.
7. Interface size: the icon left in the bottom bar opens a slider from 50% to 200% in steps of 5%. The whole window
   takes the size when the mouse button is released, at a click on the track, a wheel notch, or Left and Right. The
   size is remembered between starts. The slider stops at the largest size at which the whole window, with its title
   bar, fits on the screen it is on, without the taskbar. A remembered size that does not fit opens at the largest that
   does, and comes back on a larger screen. After a change of the size, and when the window opens, a window that is not
   completely visible is moved just far enough to be so, without the taskbar covering it (on X11, on KDE Wayland and on
   Windows; other Wayland desktops let no program move its window). While the remote window is the active window,
   Ctrl++ (also Ctrl+=) makes it 5% larger and Ctrl+- 5% smaller, within the same limits, and Ctrl+0 sets it to 100%, or
   to the largest size that fits; the keys of the number pad count too.
8. Theme: the button left of the interface size icon in the bottom bar (a half dark, half light circle) switches the
   window between a dark and a light theme at once: colours and icons. The choice is remembered
   between starts; until the first click the window follows the desktop's theme, also when that changes. The tray
   icon follows the desktop, not this button.
9. Receiver drawing: right of the model name, between it and Option and Info, a drawing of the front of the recognised
   receiver, as high as its place, centred, its proportions kept, sharp at every interface size. The drawings are the
   program's own: SVG files in `art/models/`, named after the models, made by `tools/draw_receivers.py`, without the
   names or logos of other companies but for the model number. A drawing is found by the model
   number the receiver reports: case and punctuation do not count; the letters after the number (the region letter
   H) do not count; the three letters in front (AVR, AVC, DRA) count only when drawings with different letters exist
   for the same number ("X3900" and "AVR-X3900H" find `AVC-X3900H.svg`). While searching, the place stays empty.
   For a model without a drawing the place stays empty too.

## 5. Behaviour

1. Commands to the receiver are paced, so the receiver never drops one.
2. At startup the app only asks; it never changes anything on the receiver by itself.
3. Only one copy runs at a time; a second start brings the running copy's window to the front and quits.
4. The window keeps its position across hides and logins, on X11, on KDE Wayland and on Windows. On X11 and Windows the
   app stores and restores the position itself; on KDE Wayland it stores it in a KWin window rule, which the app creates
   itself when it is missing.
5. "Start at login" in the tray menu, off by default, lets the user choose whether the app starts when they log in
   (on Windows through the user's startup list, the Run key).
6. The settings (address, MAC, model, window position, size, theme) live in the user's configuration folder (on Windows
   `%APPDATA%\chrono-remote-for-denon`). At the first start,
   when there are none yet, the receiver's address, the size, the theme and the window's place come from Denon Remote's
   settings where they exist; those are only read.
7. The program takes the place of Denon Remote. Installing it (the `.deb`, the `.rpm` or the Windows setup) uninstalls
   Denon Remote, the Python and the C++ version, where its own package or setup installed it; the Windows setup closes it first, and on Linux the program ends a copy
   that still runs at its own start. Denon Remote's settings file stays. Its "Start at login" is taken over: when it was
   on, it is on for this program, and the old entry is deleted. On Linux the command
   `denon-remote` starts this program, so the old entry works until then. When Windows cannot uninstall Denon Remote
   (the administrator question was refused), the setup says so, and Denon Remote keeps its own Start at login.

## 6. Platforms and installation

1. Linux: Debian and Ubuntu families (`.deb`) and Red Hat families such as Fedora and openSUSE (`.rpm`), on X11 and
   on Wayland. The packages carry their own Qt, so the user installs nothing else. After an install the program holds the network right that lets it reach the receiver at once after a
   restart (decision D-001).
2. Windows 10 and Windows 11: a setup made with Inno Setup (`chrono-remote-for-denon-<version>-x64-setup.exe`), with a Start
   menu entry and an uninstaller, for all users or for the person alone; it carries its own Qt and, where the
   system needs it, Microsoft's C++ runtime.
3. The icons: `art/chrono-remote-for-denon.svg` is the icon of the Start menu entry that starts the app, of the Windows
   program and setup, and of every window (title bar, taskbar, Alt+Tab)), in both themes; the tray has its own pair
   (3.4).
4. The icons inside the window are SVG files the owner can edit: `art/icons-dark/` and `art/icons-light/` hold every
   icon once for each theme, under the same name. The app recolours an icon (on, dimmed) by swapping the file's own
   colour, which is the theme's icon colour.

## 7. The About box

1. F1 in the remote window, and About… in the tray menu, open the About box; a second time brings the open box
   forward.
2. It shows the app icon, "Chrono Remote for Denon" with its version, "Copyright © 2026 Rob Vandenberg. Not
   affiliated with Denon.", the link
   `https://github.com/rob-vandenberg/chrono-remote-for-denon`, the full AGPL-3.0 licence (from `LICENSE`) in a read-only
   scrolling box, and the buttons **Check for update** and **Close**.
3. It can be resized; the first time it is centred on the remote window, after that it opens where it was left. Esc
   closes it. It follows the theme and the interface size.

## 8. Updates

With a daily automatic check and no setting.

1. The automatic check runs 10 seconds after the start when a day has passed since the last check that GitHub
   answered, and then looks every hour. A failed automatic check says nothing and is tried again later.
2. **Check for update** in the About box always checks, and shows its answers there: looking, up to date, GitHub
   could not be reached, and not installed with an installer.
3. The app knows how it was installed: `.deb`, `.rpm`, or the Windows setup. It offers the newest GitHub release
   above its own version, compared number by number, that carries the file for that install
   (`-amd64.deb`, `-x86_64.rpm`, `-x64-setup.exe`); drafts and pre-releases are left out. A copy not installed by an
   installer is never updated this way, and says so.
4. The **Update available** window names the available and the installed version, links to the release notes, and
   has **Download** (the default), **Skip this update** and **Cancel**. A skipped version is not offered again by the
   automatic check. An update found by the automatic check waits until the remote window is on screen, and never
   takes the keyboard.
5. The download goes to the Downloads folder, shows its progress and can be stopped. It is checked against GitHub's
   SHA-256 fingerprint; a file that does not match is never kept or installed.
6. Linux: **Install** runs the system's own package tool through `pkexec`, which asks for the password itself; then
   **Restart** (closes the app and starts the new version) and **Close** (closes only the window). Windows: the app
   closes, and the setup installs and starts the new version.
7. The requests to GitHub carry only the program's name and version.
