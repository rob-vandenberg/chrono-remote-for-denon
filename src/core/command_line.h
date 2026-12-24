// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

#include <QString>
#include <QStringList>

// --- Version ------------------------------------------------------------
// command_line.h 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

// The program's own options.
struct Options {
    QString host;       // empty: find the receiver automatically
    int port = 23;
    bool show = false;  // open the remote at startup
    bool help = false;
    QString error;      // what is wrong with the command line; empty when it is right
};

Options parseCommandLine(const QStringList &arguments);  // the first one is the program itself
QString commandLineHelp();
