// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

#include "core/releases.h"

#include <QStringList>

// --- Version ------------------------------------------------------------
// install_kind.h 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

// Where the .deb and .rpm put it.
inline constexpr char installedProgram[] = "/opt/chrono-remote-for-denon/chrono-remote-for-denon";

InstallKind installKind();

// The system's own package tool, started through pkexec, which asks for the password itself; empty when the system has
// none.
QStringList installCommand(InstallKind kind, const QString &path);
