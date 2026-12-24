#!/bin/sh
#
# SPDX-License-Identifier: AGPL-3.0-only
#
# Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
# Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>
#
# --- Version ------------------------------------------------------------
# postinstall.sh 3.0.58
#
# --- Version history ----------------------------------------------------
# v3.0.58: Initial release
#
# Runs as root after every install and update of the .deb and .rpm. The right lets Chrono Remote for Denon ask the receiver
# directly at its network card address: some receivers ignore the system's broadcast lookup, and are otherwise
# unreachable for minutes after a restart. The right is
# permitted only (+p): Linux then starts the program also where the right is not available. Without the right the
# program works, without that question.
PROGRAM=/opt/chrono-remote-for-denon/chrono-remote-for-denon
if ! setcap cap_net_raw+p "$PROGRAM"; then
    echo "chrono-remote-for-denon: could not give $PROGRAM the network right; after a restart it may take minutes to find" \
         "the receiver." >&2
fi
exit 0
