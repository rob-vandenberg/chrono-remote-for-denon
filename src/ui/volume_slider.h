// SPDX-License-Identifier: AGPL-3.0-only
// Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
// Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

#pragma once

#include <QSlider>

// --- Version ------------------------------------------------------------
// volume_slider.h 3.0.58

// --- Version history ----------------------------------------------------
// v3.0.58: Initial release

// A slider that jumps to wherever the track is clicked, and moves exactly one step per wheel notch.
class VolumeSlider : public QSlider
{
    Q_OBJECT

public:
    explicit VolumeSlider(QWidget *parent = nullptr);

protected:
    void mousePressEvent(QMouseEvent *event) override;
    void mouseReleaseEvent(QMouseEvent *event) override;
    void wheelEvent(QWheelEvent *event) override;

private:
    int m_wheelRest = 0;
};
