// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

#include <QObject>
#include <QString>

#include <memory>

// --- Version ------------------------------------------------------------
// taskbar_theme.h 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

// Windows: the taskbar has a theme of its own, and Qt reports only changes of the programs' theme. This watches the
// setting itself. It does nothing on other systems.
class TaskbarTheme : public QObject
{
    Q_OBJECT

public:
    static QString settingsKey();  // under HKEY_CURRENT_USER

    explicit TaskbarTheme(const QString &key = settingsKey(), QObject *parent = nullptr);
    ~TaskbarTheme() override;

signals:
    void changed();

private:
    struct Watch;
    std::unique_ptr<Watch> m_watch;
};
