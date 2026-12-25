# Development log of Chrono Remote for Denon

Append-only: one entry per finished task.

## 2026-12-25, 3.0.58: Chrono Remote for Denon

The program continues Denon Remote 2.0.57 under a name of its own, as a new project: its own folder, settings, start at
login, setup and updates, so both programs can be installed side by side. The first start takes over the receiver's
address, the size, the theme and the window's place from Denon Remote, and only reads there.

The photos of the receivers are replaced by 13 own drawings (SVG), made by `tools/draw_receivers.py`. A receiver without a
drawing shows only its name; the brand logo is gone. The About box and the README say "Not affiliated with Denon".

## 2026-12-25, 3.0.60: takes the place of Denon Remote

Installing the program uninstalls Denon Remote: the `.deb` and `.rpm` name it as replaced, and the Windows setup closes it
and runs its uninstaller. At its start on Linux the program ends a copy of Denon Remote that still runs, and takes over its
Start at login; on Windows the setup does that. A program with a right of its own hides its path from other programs, so
the running copy is found by its name and user in `/proc/<number>/status`. The packages
keep the command `denon-remote` for this program, so the old login entry works before the first start. There is no 3.0.59.

## 2026-12-25, 3.0.61: five more receivers

`tools/draw_receivers.py` also draws the AVC-X3800H, AVC-X4700H, AVC-S660H, AVR-X1700H and DRA-800H, so there are 18
drawings. They show only the front: no antennas and no top of the housing. The other 13 drawings did not change.

## 2026-12-25, 3.0.62: the address dialog on Windows

In the dark theme, OK and Cancel of the address dialog were light text on Windows' own light buttons. `QInputDialog` makes
its buttons late, after our look was applied, so they kept the desktop's style. The program now makes them first. The test
checks the style of every part of the address dialog and the update window, not only the colours.
