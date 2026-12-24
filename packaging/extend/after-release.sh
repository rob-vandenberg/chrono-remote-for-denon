#!/usr/bin/env bash
#
# SPDX-License-Identifier: AGPL-3.0-only
#
# Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
# Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>
#
# --- Version ------------------------------------------------------------
# after-release.sh 3.0.58
#
# --- Version history ----------------------------------------------------
# v3.0.58: Initial release
#
# Runs at the end of release.sh: the release's title gets the program's name as it is written, with a small "for".
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
VERSION="$(sed -n 's/^project([^ )]* VERSION \([0-9.]*\).*/\1/p' CMakeLists.txt)"
REPOSITORY="$(git remote get-url origin | sed -E 's#^https://github\.com/##; s#\.git$##')"
gh release edit "$VERSION" --repo "$REPOSITORY" --title "Chrono Remote for Denon $VERSION" >/dev/null
echo "The release is titled Chrono Remote for Denon $VERSION."
