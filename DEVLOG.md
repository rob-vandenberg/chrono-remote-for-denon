# Development log of Chrono Remote for Denon

Append-only: one entry per finished task.

## 2026-12-25, 3.0.58: Chrono Remote for Denon

The program continues Denon Remote 2.0.57 under a name of its own, as a new project: its own folder, settings, start at
login, setup and updates, so both programs can be installed side by side. The first start takes over the receiver's
address, the size, the theme and the window's place from Denon Remote, and only reads there.

The photos of the receivers are replaced by 13 own drawings (SVG), made by `tools/draw_receivers.py`. A receiver without a
drawing shows only its name; the brand logo is gone. The About box and the README say "Not affiliated with Denon".
