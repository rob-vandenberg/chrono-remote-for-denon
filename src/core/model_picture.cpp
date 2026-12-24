// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#include "core/model_picture.h"

#include <QDir>
#include <QFileInfo>
#include <QRegularExpression>

// --- Version ------------------------------------------------------------
// model_picture.cpp 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

using namespace Qt::StringLiterals;

std::optional<ModelKey> modelKey(const QString &name)
{
    static const QRegularExpression punctuation(u"[^A-Z0-9]"_s);
    static const QRegularExpression model(u"\\A(?:([A-Z]{3})(?=[A-Z]?[0-9]))?([A-Z]?[0-9]+)[A-Z]*\\z"_s);
    const QRegularExpressionMatch match = model.match(name.toUpper().remove(punctuation));
    if (!match.hasMatch())
        return std::nullopt;
    return ModelKey{match.captured(1), match.captured(2)};
}

QString modelPicture(const QString &model, const QString &folder)
{
    const std::optional<ModelKey> wanted = modelKey(model);
    if (!wanted)
        return {};
    QString first;
    const QFileInfoList drawings = QDir(folder).entryInfoList({u"*.svg"_s}, QDir::Files, QDir::Name);
    for (const QFileInfo &drawing : drawings) {
        const std::optional<ModelKey> key = modelKey(drawing.completeBaseName());
        if (!key || key->number != wanted->number)
            continue;
        if (key->prefix == wanted->prefix)
            return drawing.filePath();
        if (first.isEmpty())
            first = drawing.filePath();
    }
    return first;
}
