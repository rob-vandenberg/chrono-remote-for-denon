// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#include "core/command_line.h"

#include "core/receiver.h"

#include <QCommandLineParser>

// --- Version ------------------------------------------------------------
// command_line.cpp 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

using namespace Qt::StringLiterals;

Options parseCommandLine(const QStringList &arguments)
{
    const QCommandLineOption host(u"host"_s, {}, u"HOST"_s);
    const QCommandLineOption port(u"port"_s, {}, u"PORT"_s, QString::number(Receiver::standardPort));
    const QCommandLineOption show(u"show"_s);
    const QCommandLineOption help(QStringList{u"h"_s, u"help"_s});
    QCommandLineParser parser;
    parser.addOptions({host, port, show, help});

    Options options;
    if (!parser.parse(arguments)) {
        options.error = parser.errorText();
        return options;
    }
    options.host = parser.value(host);
    options.show = parser.isSet(show);
    options.help = parser.isSet(help);
    bool isNumber = false;
    options.port = parser.value(port).toInt(&isNumber);
    if (!isNumber || options.port < 1 || options.port > 65535)
        options.error = u"The port must be a number from 1 to 65535: %1"_s.arg(parser.value(port));
    else if (!parser.positionalArguments().isEmpty())
        options.error = u"Unknown argument: %1"_s.arg(parser.positionalArguments().first());
    return options;
}

QString commandLineHelp()
{
    return u"Usage: chrono-remote-for-denon [--host HOST] [--port PORT] [--show]\n\n"
           "Chrono Remote for Denon: a system tray remote control for Denon AV receivers.\n\n"
           "  -h, --help   show this help and quit\n"
           "  --host HOST  receiver address (default: find it automatically)\n"
           "  --port PORT  receiver port (default: 23)\n"
           "  --show       open the remote at startup"_s;
}
