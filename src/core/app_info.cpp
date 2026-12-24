// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#include "core/app_info.h"

#include <QCoreApplication>
#include <QDir>
#include <QFile>

#include <cstdio>

// --- Version ------------------------------------------------------------
// app_info.cpp 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

using namespace Qt::StringLiterals;

namespace app {

QString version()
{
    return QStringLiteral(CHRONO_REMOTE_FOR_DENON_VERSION);
}

QString title()
{
    return u"Chrono Remote for Denon "_s + version();
}

QString programFolder()
{
    return QCoreApplication::applicationDirPath();
}

QString artFile(const QString &fileName)
{
    return programFolder() + u"/art/"_s + fileName;
}

QString modelsFolder()
{
    return artFile(u"models"_s);
}

QString licenceText()
{
    QFile file(programFolder() + u"/LICENSE"_s);
    if (!file.open(QIODevice::ReadOnly | QIODevice::Text))
        return {};
    return QString::fromUtf8(file.readAll());
}

QString configHome()
{
    const QString folder = qEnvironmentVariable(windows ? "APPDATA" : "XDG_CONFIG_HOME");
    if (!folder.isEmpty())
        return QDir::fromNativeSeparators(folder);
    return QDir::homePath() + (windows ? u"/AppData/Roaming"_s : u"/.config"_s);
}

void warn(const QString &text)
{
    std::fprintf(stderr, "%s\n", qPrintable(text));
}

} // namespace app
