// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

#include <QString>
#include <QStringList>

// --- Version ------------------------------------------------------------
// autostart.h 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

// "Start at login". Linux: an entry in the autostart folder, a copy of the menu entry. Windows: the user's Run key.
namespace autostart {

QString startCommand();        // the command that starts this same copy
QString entryPath();           // Linux
extern QString windowsRunKey;  // under HKEY_CURRENT_USER; the tests use a key of their own

bool isEnabled();
// Returns what went wrong; empty when it worked.
QString set(bool on);

} // namespace autostart
