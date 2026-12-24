#!/usr/bin/env bash
#
# SPDX-License-Identifier: AGPL-3.0-only
#
# Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
# Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>
#
# --- Version ------------------------------------------------------------
# before-start.sh 3.0.58
#
# --- Version history ----------------------------------------------------
# v3.0.58: Initial release
#
# Sourced in every test container right before the start of the program: settings that name a receiver that does not
# exist, so a test never connects to a real receiver on the network.
mkdir -p "$HOME/.config/chrono-remote-for-denon"
echo '{"host": "127.0.0.1", "mac": "000000000000"}' >"$HOME/.config/chrono-remote-for-denon/config.json"
