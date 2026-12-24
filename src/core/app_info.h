// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

#include <QString>
#include <QStringList>

// --- Version ------------------------------------------------------------
// app_info.h 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

// The names, addresses and folders of the program itself.
namespace app {

#ifdef Q_OS_WIN
inline constexpr bool windows = true;
#else
inline constexpr bool windows = false;
#endif
#ifdef Q_OS_LINUX
inline constexpr bool onLinux = true;
#else
inline constexpr bool onLinux = false;
#endif

inline constexpr char name[] = "Chrono Remote for Denon";
// The name of the menu entry (chrono-remote-for-denon.desktop), the icon and the window class.
inline constexpr char id[] = "chrono-remote-for-denon";
inline constexpr char repositoryPage[] = "https://github.com/rob-vandenberg/chrono-remote-for-denon";

QString version();  // x.y.z, from CMakeLists.txt
QString title();    // "Chrono Remote for Denon x.y.z", the title bar of the remote window

// The folder with art/, fonts/ and LICENSE: beside the program.
QString programFolder();
QString artFile(const QString &fileName);     // a file in art/
QString modelsFolder();                   // art/models: a drawing of the front per receiver model
QString licenceText();                    // LICENSE exactly as the file holds it

// The user's configuration folder. The tests point it at a temporary folder through the environment.
QString configHome();

void warn(const QString &text);           // a line on the error output

} // namespace app
