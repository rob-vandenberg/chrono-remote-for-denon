// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

#include <QJsonArray>
#include <QString>

#include <array>
#include <optional>

// --- Version ------------------------------------------------------------
// releases.h 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

// A version x.y.z, compared number by number.
using VersionNumbers = std::array<int, 3>;
std::optional<VersionNumbers> versionNumbers(const QString &text);  // nothing for anything but x.y.z
QString versionText(const VersionNumbers &version);

// How this copy was installed; an update is offered for the first three only.
enum class InstallKind { None, Deb, Rpm, Setup };

// A newer version, and the file of it for this kind of install.
struct UpdateOffer {
    VersionNumbers version{};
    QString page;  // the release notes; empty when unknown
    QString name;
    QString url;
    qint64 size = 0;
    QString sha256;
};

// The newest release above the running version that carries the file of this kind of install. Drafts, pre-releases,
// the skipped version and every version below it are left out, and so is a file without GitHub's fingerprint.
std::optional<UpdateOffer> newestUpdate(const QJsonArray &releases, InstallKind kind, const VersionNumbers &running,
                                        const std::optional<VersionNumbers> &skipped = std::nullopt);
