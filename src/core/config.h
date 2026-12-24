// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

#include <QJsonObject>
#include <QString>

// --- Version ------------------------------------------------------------
// config.h 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

// The user's settings: config.json in the configuration folder.
class Config
{
public:
    static QString filePath();
    static QString earlierFilePath();   // of Denon Remote, an earlier program: only read, never changed
    static Config load();               // at the first start with the receiver and the look of the earlier program
    static Config inMemory();           // for the tests: save() writes nothing

    QJsonObject values;

    bool save() const;  // false, with a line on the error output, when it could not be written
    // Sets the value (a null value removes it) and saves.
    void store(const QString &key, const QJsonValue &value);

private:
    bool m_onDisk = true;
};
