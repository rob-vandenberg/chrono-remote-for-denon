// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

#include <QString>

#include <optional>

// --- Version ------------------------------------------------------------
// model_picture.h 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

// A receiver model's name, compared as people write it: "AVC-X3900H" is AVC and X3900, "x3900" is only X3900. Case and
// punctuation do not count, nor do the letters after the number (the region letter H, and extras like DAB).
struct ModelKey {
    QString prefix;  // the three letters in front (AVR, AVC, DRA); may be empty
    QString number;
};

std::optional<ModelKey> modelKey(const QString &name);

// The drawing in folder of a reported model: the one with the same number. The prefix decides only between drawings of
// the same number: then the one with the receiver's prefix, else the first by name. Empty when there is none.
QString modelPicture(const QString &model, const QString &folder);
