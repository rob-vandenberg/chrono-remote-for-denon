// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

class QApplication;

// --- Version ------------------------------------------------------------
// qt_setup.h 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

namespace qt_setup {

// What Qt gets as its command line: the program name and -nograb, so an open menu or drop-down never takes the
// keyboard and mouse of the whole desktop (L-9). The program's own options are read from the original arguments. The
// result lives until the program ends, as Qt needs.
struct Arguments {
    int count;
    char **values;
};
Arguments &arguments(const char *program);

// Noto Sans from the fonts folder becomes the font of the whole program, at the system's size. Without the files the
// system font stays.
void useNotoSans(QApplication &application);

} // namespace qt_setup
