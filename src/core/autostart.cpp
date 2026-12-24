// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#include "core/autostart.h"

#include "core/app_info.h"

#include <QCoreApplication>
#include <QDir>
#include <QFile>
#include <QFileInfo>
#include <QSettings>
#include <QStandardPaths>

// --- Version ------------------------------------------------------------
// autostart.cpp 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

using namespace Qt::StringLiterals;

namespace autostart {

QString windowsRunKey = u"Software\\Microsoft\\Windows\\CurrentVersion\\Run"_s;

namespace {

const QString runName = u"Chrono Remote for Denon"_s;

QString folder()
{
    return app::configHome() + u"/autostart/"_s;
}

bool exists(const QString &path)
{
    return QFileInfo::exists(path);
}

QSettings runKey()
{
    return QSettings(u"HKEY_CURRENT_USER\\"_s + windowsRunKey, QSettings::NativeFormat);
}

QString setOnWindows(bool on)
{
    QSettings key = runKey();
    if (on)
        key.setValue(runName, startCommand());
    else
        key.remove(runName);
    key.sync();
    return key.status() == QSettings::NoError ? QString() : u"Windows refused the change."_s;
}

QString removeEntry()
{
    QFile file(entryPath());
    return file.exists() && !file.remove() ? file.errorString() : QString();
}

// A copy of the menu entry, or a small one of its own when the program was started from a folder.
QByteArray entryText()
{
    const QString menuEntry = QStandardPaths::locate(QStandardPaths::ApplicationsLocation,
                                                     QLatin1StringView(app::id) + u".desktop"_s);
    QFile file(menuEntry);
    if (!menuEntry.isEmpty() && file.open(QIODevice::ReadOnly))
        return file.readAll();
    return u"[Desktop Entry]\nType=Application\nName=%1\nExec=%2\nIcon=%3\nTerminal=false\n"_s
        .arg(QLatin1StringView(app::name), startCommand(), QLatin1StringView(app::id)).toUtf8();
}

QString setOnLinux(bool on)
{
    if (!on)
        return removeEntry();
    QDir().mkpath(folder());
    QFile file(entryPath());
    if (!file.open(QIODevice::WriteOnly) || file.write(entryText()) < 0 || !file.flush())
        return file.errorString();
    return {};
}

} // namespace

QString startCommand()
{
    return u'"' + QDir::toNativeSeparators(QCoreApplication::applicationFilePath()) + u'"';
}

QString entryPath()
{
    return folder() + QLatin1StringView(app::id) + u".desktop"_s;
}

bool isEnabled()
{
    if (app::windows)
        return runKey().contains(runName);
    return exists(entryPath());
}

QString set(bool on)
{
    const QString error = app::windows ? setOnWindows(on) : setOnLinux(on);
    if (!error.isEmpty())
        app::warn(u"Could not change starting at login: "_s + error);
    return error;
}

} // namespace autostart
