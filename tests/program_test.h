// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

#include "core/state.h"
#include "fake_receiver.h"
#include "ui/application.h"

#include <QAction>
#include <QApplication>
#include <QMenu>
#include <QTemporaryDir>
#include <QTest>

#include <memory>

// --- Version ------------------------------------------------------------
// program_test.h 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

// The start of every test program: no real screen, and settings in a temporary folder, never the real ones.
class TestEnvironment
{
public:
    TestEnvironment();

private:
    QTemporaryDir m_settings;
};

#define CHRONO_REMOTE_FOR_DENON_TEST_MAIN(TestClass) \
    int main(int argc, char *argv[]) \
    { \
        const TestEnvironment environment; \
        QApplication application(argc, argv); \
        QApplication::setQuitOnLastWindowClosed(false); \
        TestClass test; \
        return QTest::qExec(&test, argc, argv); \
    }

// Sets what only the receiver can: a sound mode list the stand-in does not have.
class StateProbe
{
public:
    static void setModes(State &state, const QStringList &options, const QString &active);
    static bool asksListSoon(const State &state);  // after a change of mode the program asks for the list a little later
};

// Every test gets its own stand-in receiver and its own running program, which has read the receiver's state.
class ProgramTest : public QObject
{
    Q_OBJECT

protected:
    void startProgram();
    void stopProgram();
    bool isSettled() const;  // every command was sent and answered

    State &state() { return program->state; }
    RemoteWindow &window() { return program->window; }
    const RemoteWindow::Parts &parts() { return program->window.parts(); }
    static QAction *action(const QMenu *menu, const QString &text);

    std::unique_ptr<FakeReceiver> fake;
    std::unique_ptr<Application> program;
};
