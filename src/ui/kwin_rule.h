// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

#include <QString>

// --- Version ------------------------------------------------------------
// kwin_rule.h 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

// KDE Wayland: a program can't place its own window there, so a KWin window rule keeps the position.
namespace kwin_rule {

// The remote window's title, as a regular expression: not the About box, the update window or the address dialog.
inline const QString remoteTitle = QStringLiteral("^Chrono Remote for Denon [0-9.]+$");
// KWin tells windows apart by title only. This invisible character ends the title of the address dialog, which reads
// the same as the remote window's.
inline constexpr QChar otherWindow(0x2060);

// Creates the rule for the remote window alone, or limits an earlier version's rule to it, and removes the rule of the
// old name (its position is kept). True when the rules changed.
bool ensure();
void storePosition(const QString &position);  // "x,y"

} // namespace kwin_rule
