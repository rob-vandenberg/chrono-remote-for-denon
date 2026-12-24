// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

#include <QRect>

// --- Version ------------------------------------------------------------
// free_place.h 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

class QScreen;

// Without the taskbar and other panels. On Wayland a program is not told where they are, so they count as free there.
QRect freePlace(const QScreen *screen);
