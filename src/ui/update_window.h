// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

#include <QDialog>

// --- Version ------------------------------------------------------------
// update_window.h 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

class QDialogButtonBox;
class QLabel;
class QProgressBar;
class QPushButton;
class QSpacerItem;
class QVBoxLayout;
class Updater;

// Update available: the version, the release notes, Download, Skip this update and Cancel; then the download, Install,
// and Restart or Close.
class UpdateWindow : public QDialog
{
    Q_OBJECT

public:
    explicit UpdateWindow(Updater &updater, QWidget *parent = nullptr);

    void restyle();      // the theme and interface size of the moment
    void showQuietly();  // without taking the keyboard from someone who is typing
    void reject() override;

    QLabel *message;
    QLabel *notes;
    QLabel *folder;
    QLabel *problem;
    QProgressBar *progress;
    QPushButton *skipButton;
    QPushButton *downloadButton;
    QPushButton *stopButton;
    QPushButton *installButton;
    QPushButton *restartButton;
    QPushButton *closeButton;

private:
    void showState();
    void showTexts();
    void showButtons();

    Updater &m_updater;
    QDialogButtonBox *m_buttons;
    QVBoxLayout *m_layout;
    QSpacerItem *m_room;
};
