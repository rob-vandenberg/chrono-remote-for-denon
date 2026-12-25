// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#include "core/earlier_program.h"

#include "core/app_info.h"
#include "core/autostart.h"

#include <QCoreApplication>
#include <QDir>
#include <QElapsedTimer>
#include <QFile>
#include <QFileInfo>
#include <QThread>

#ifdef Q_OS_LINUX
#include <csignal>
#include <unistd.h>
#endif

// --- Version ------------------------------------------------------------
// earlier_program.cpp 3.0.60

// --- Version history ----------------------------------------------------
// v3.0.60: Initial release

using namespace Qt::StringLiterals;

namespace earlier_program {

namespace {

#ifdef Q_OS_LINUX
constexpr int longestWaitMs = 3000;

// The running programs of this user with this name, this one left out: started by the old command, it has that name too.
// /proc/<number>/status is readable for every program, also for one
// with a right of its own, whose path the system keeps to itself.
QList<pid_t> running(const QString &processName)
{
    QList<pid_t> found;
    const QStringList numbers = QDir(u"/proc"_s).entryList({u"[1-9]*"_s}, QDir::Dirs);
    for (const QString &number : numbers) {
        if (number.toLongLong() == QCoreApplication::applicationPid())
            continue;
        QFile file(u"/proc/%1/status"_s.arg(number));
        if (!file.open(QIODevice::ReadOnly))
            continue;
        const QByteArrayList lines = file.readAll().split('\n');
        bool sameName = false;
        bool sameUser = false;
        bool ended = false;  // it only waits for its parent to take note
        for (const QByteArray &line : lines) {
            if (line.startsWith("Name:"))
                sameName = QString::fromUtf8(line.sliced(5).trimmed()) == processName;
            else if (line.startsWith("State:"))
                ended = line.sliced(6).trimmed().startsWith('Z');
            else if (line.startsWith("Uid:"))
                sameUser = line.sliced(4).trimmed().split('\t').first().toUInt() == ::getuid();
        }
        if (sameName && sameUser && !ended)
            found.append(number.toInt());
    }
    return found;
}
#endif

} // namespace

bool close(const QString &processName)
{
#ifdef Q_OS_LINUX
    const QList<pid_t> copies = running(processName);
    for (const pid_t copy : copies)
        ::kill(copy, SIGTERM);
    QElapsedTimer waited;
    waited.start();
    while (!copies.isEmpty() && !running(processName).isEmpty() && waited.elapsed() < longestWaitMs)
        QThread::msleep(50);
    return !copies.isEmpty();
#else
    Q_UNUSED(processName);
    return false;
#endif
}

void takeOverStartAtLogin(const QString &program)
{
    if (app::windows || QFileInfo::exists(program))
        return;
    QStringList entries;
    for (const QString &name : {u"denon-remote"_s, u"denonremote"_s, u"denremote"_s}) {  // its names over the years
        const QString entry = app::configHome() + u"/autostart/"_s + name + u".desktop"_s;
        if (QFileInfo::exists(entry))
            entries.append(entry);
    }
    if (entries.isEmpty() || (!autostart::isEnabled() && !autostart::set(true).isEmpty()))
        return;  // nothing to take over, or it did not work: the next start tries again
    for (const QString &entry : std::as_const(entries))
        QFile::remove(entry);
}

} // namespace earlier_program
