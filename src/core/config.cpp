// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#include "core/config.h"

#include "core/app_info.h"

#include <QDir>
#include <QFile>
#include <QFileInfo>
#include <QJsonDocument>
#include <QSaveFile>

// --- Version ------------------------------------------------------------
// config.cpp 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

using namespace Qt::StringLiterals;

QString Config::filePath()
{
    return app::configHome() + u'/' + QLatin1StringView(app::id) + u"/config.json"_s;
}

QString Config::earlierFilePath()
{
    return app::configHome() + u"/denon-remote/config.json"_s;
}

namespace {

QJsonObject valuesOf(const QString &path)
{
    QFile file(path);
    return file.open(QIODevice::ReadOnly) ? QJsonDocument::fromJson(file.readAll()).object() : QJsonObject();
}

} // namespace

Config Config::load()
{
    Config config;
    if (QFileInfo::exists(filePath())) {
        config.values = valuesOf(filePath());
        return config;
    }
    // The first start: the receiver and the look come along, not what the other program noted about its own updates.
    const QJsonObject earlier = valuesOf(earlierFilePath());
    for (const QString &key : {u"host"_s, u"mac"_s, u"card"_s, u"size"_s, u"theme"_s, u"window"_s}) {
        if (earlier.contains(key))
            config.values[key] = earlier[key];
    }
    return config;
}

Config Config::inMemory()
{
    Config config;
    config.m_onDisk = false;
    return config;
}

bool Config::save() const
{
    if (!m_onDisk)
        return true;
    QDir().mkpath(QFileInfo(filePath()).path());
    QSaveFile file(filePath());  // a full disk leaves the settings there were
    if (file.open(QIODevice::WriteOnly) && file.write(QJsonDocument(values).toJson()) >= 0 && file.commit())
        return true;
    app::warn(u"Could not save the settings: "_s + file.errorString());
    return false;
}

void Config::store(const QString &key, const QJsonValue &value)
{
    if (value.isNull())
        values.remove(key);
    else
        values[key] = value;
    save();
}
