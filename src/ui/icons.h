// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

#include <QIcon>
#include <QPixmap>
#include <QString>

// --- Version ------------------------------------------------------------
// icons.h 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

// The icons: SVG files in art/ the owner can edit.
namespace icons {

QString applicationIconFile();                    // art/chrono-remote-for-denon.svg, in every theme
QString trayIconFile(bool dark);                  // the tray has its own pair, drawn for its small size
QIcon fromFile(const QString &path);              // a receiver front panel when the file is missing or broken

// An icon of the current theme, art/icons-dark/<name>.svg or art/icons-light/<name>.svg, in the given colour: the
// theme's icon colour in the file is swapped for it. Without a colour the file's own stays.
QString file(const QString &name);
QPixmap pixmap(const QString &name, const QString &colour, int size);
// size in pixels, 0 for 24 design pixels; checkedColour is for a button that is on.
QIcon icon(const QString &name, const QString &colour = {}, const QString &checkedColour = {}, int size = 0);

// A drawing in its own colours, as large as fits size with its proportions kept, sharp at the screen's pixel ratio.
// Null when the file is missing or broken.
QPixmap drawing(const QString &path, const QSize &size, double ratio);

// The small dot before the active sound mode; an empty one of the same size keeps the other names in line.
QIcon modeDot(bool on);

} // namespace icons
