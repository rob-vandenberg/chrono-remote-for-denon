// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

#include <QString>

// --- Version ------------------------------------------------------------
// earlier_program.h 3.0.60

// --- Version history ----------------------------------------------------
// v3.0.60: Initial release

// Denon Remote, whose place this program takes. Installing this one uninstalls it (packaging/); what is left for the
// program itself on Linux is here. On Windows the setup does all of it.
namespace earlier_program {

inline constexpr char installedPath[] = "/opt/denon-remote/denon-remote";

// Ends a copy of this user that still runs, also when its files are gone already, and waits until it has ended: a
// receiver may accept only one remote. Returns whether there was one.
bool close(const QString &processName = QStringLiteral("denon-remote"));

// "Start at login" was on for the uninstalled program: it is on for this one, and the old entry, which would start
// nothing any more, goes.
void takeOverStartAtLogin(const QString &program = QLatin1StringView(installedPath));

} // namespace earlier_program
