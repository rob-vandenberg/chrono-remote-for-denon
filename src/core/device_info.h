// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

#include <QString>

#include <functional>

// --- Version ------------------------------------------------------------
// device_info.h 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

class QNetworkAccessManager;
class QObject;

// What the receiver's web interface says about it (Deviceinfo.xml); empty where it says nothing.
struct DeviceDetails {
    QString model;
    QString mac;
    QString zones;
};

// Picks the few fields needed without trusting the structure of the XML.
DeviceDetails parseDeviceInfo(const QString &xml);

// The port of the receiver's web interface; the tests set the port of their stand-in.
extern int deviceInfoPort;

// Asks the receiver, and calls done with its answer (empty when it gave none), unless context is gone by then.
void fetchDeviceInfo(QNetworkAccessManager &network, const QString &host, QObject *context,
                     std::function<void(const DeviceDetails &)> done);
