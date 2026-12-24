// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

#include <QObject>
#include <QUdpSocket>

// --- Version ------------------------------------------------------------
// discovery.h 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

// Sends a network search (SSDP) for Denon receivers and reports each one that answers.
class Discovery : public QObject
{
    Q_OBJECT

public:
    explicit Discovery(QObject *parent = nullptr);
    void probe();

signals:
    void found(const QString &host);

private:
    void read();

    QUdpSocket m_socket;
};
