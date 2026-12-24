// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

#include <QDialog>

// --- Version ------------------------------------------------------------
// about_box.h 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

class Config;
class QHBoxLayout;
class QLabel;
class QPlainTextEdit;
class QPushButton;
class QScrollBar;
class QSpacerItem;
class QVBoxLayout;
class Updater;

// The icon, the name and version, the copyright, the repository link, the licence, Check for update and Close.
class AboutBox : public QDialog
{
    Q_OBJECT

public:
    AboutBox(Updater &updater, Config &config, QWidget *parent = nullptr);

    bool isPlaced() const { return m_placed; }  // at the place and size it had when it was last closed
    void restyle();                             // the theme and interface size of the moment
    void done(int result) override;

    QLabel *icon;
    QLabel *name;
    QLabel *copyright;
    QLabel *page;
    QPlainTextEdit *licence;
    QScrollBar *scroll;
    QPushButton *checkButton;
    QLabel *answer;
    QPushButton *closeButton;

private:
    void buildTop();
    void buildLicence();
    void buildButtons();
    void setColours();
    void setFonts();
    void setSizes();
    void showAnswer();

    Updater &m_updater;
    Config &m_config;
    bool m_placed = false;
    QWidget *m_words;
    QVBoxLayout *m_layout;
    QHBoxLayout *m_top;
    QHBoxLayout *m_field;
    QHBoxLayout *m_buttons;
    QSpacerItem *m_room;
};
