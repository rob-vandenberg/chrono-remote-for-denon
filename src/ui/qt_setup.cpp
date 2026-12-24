// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#include "ui/qt_setup.h"

#include "core/app_info.h"

#include <QApplication>
#include <QFontDatabase>

// --- Version ------------------------------------------------------------
// qt_setup.cpp 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

using namespace Qt::StringLiterals;

namespace qt_setup {

Arguments &arguments(const char *program)
{
    static QByteArray name(program);
    static QByteArray noGrab("-nograb");
    static char *values[]{name.data(), noGrab.data(), nullptr};
    static Arguments result{2, values};
    return result;
}

void useNotoSans(QApplication &application)
{
    QStringList families;
    for (const QString &file : {u"NotoSans-Regular.ttf"_s, u"NotoSans-Bold.ttf"_s}) {
        const int id = QFontDatabase::addApplicationFont(app::programFolder() + u"/fonts/"_s + file);
        if (id >= 0)
            families += QFontDatabase::applicationFontFamilies(id);
    }
    if (families.isEmpty())
        return;
    QFont font = application.font();
    font.setFamily(families.first());
    application.setFont(font);
}

} // namespace qt_setup
