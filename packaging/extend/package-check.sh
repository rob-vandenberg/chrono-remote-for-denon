#!/usr/bin/env bash
#
# SPDX-License-Identifier: AGPL-3.0-only
#
# Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
# Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>
#
# --- Version ------------------------------------------------------------
# package-check.sh 3.0.61
#
# --- Version history ----------------------------------------------------
# v3.0.61: Five more receiver drawings
# v3.0.60: The command of Denon Remote starts this program
# v3.0.58: Initial release
#
# Runs in every test container of build.sh, as an ordinary person, after the package is installed (G-18.7).
set -euo pipefail
LICENSE_FILE=/opt/chrono-remote-for-denon/LICENSE
[[ -s "$LICENSE_FILE" ]] || { echo "$LICENSE_FILE is missing: the About box would show no licence." >&2; exit 1; }
grep -q "GNU AFFERO GENERAL PUBLIC LICENSE" "$LICENSE_FILE" || { echo "$LICENSE_FILE is not the AGPL-3.0." >&2; exit 1; }
echo "package-check: LICENSE is in the program folder."
for font in NotoSans-Regular.ttf NotoSans-Bold.ttf OFL.txt; do
    [[ -s "/opt/chrono-remote-for-denon/fonts/$font" ]] || { echo "/opt/chrono-remote-for-denon/fonts/$font is missing." >&2; exit 1; }
done
echo "package-check: the Noto Sans fonts are in the program folder."
for model in AVC-X3900H AVC-X3800H AVC-X4700H AVC-S660H AVR-X1700H DRA-800H; do
    DRAWING=/opt/chrono-remote-for-denon/art/models/$model.svg
    [[ -s "$DRAWING" ]] || { echo "$DRAWING is missing: the window would show no receiver." >&2; exit 1; }
done
echo "package-check: the drawings of the receivers are in the program folder."
THEME=/opt/chrono-remote-for-denon/plugins/platformthemes/libqgtk3.so
[[ -s "$THEME" ]] || { echo "$THEME is missing: the window would not follow a dark GTK desktop." >&2; exit 1; }
echo "package-check: the plugin for the theme of GTK desktops is in the program folder."
GETCAP=$(command -v getcap || echo /usr/sbin/getcap)
"$GETCAP" /opt/chrono-remote-for-denon/chrono-remote-for-denon | grep -q cap_net_raw \
    || { echo "/opt/chrono-remote-for-denon/chrono-remote-for-denon lacks the network right: the receiver may not be found after a restart." >&2; exit 1; }
echo "package-check: the program has the network right CAP_NET_RAW."
[[ "$(readlink -f /usr/bin/denon-remote)" == /opt/chrono-remote-for-denon/chrono-remote-for-denon ]] \
    || { echo "The command denon-remote does not start this program: Denon Remote's Start at login would be lost." >&2; exit 1; }
