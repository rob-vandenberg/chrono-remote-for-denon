# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

# --- Version ------------------------------------------------------------
# warnings.cmake 3.0.58

# --- Version history ----------------------------------------------------
# v3.0.58: Initial release

# Warnings are errors in every target of our own, so a clean build is checked by the build itself.
function(chrono_remote_for_denon_strict_warnings target)
    if(MSVC)
        target_compile_options(${target} PRIVATE /W4 /WX)
    else()
        target_compile_options(${target} PRIVATE -Wall -Wextra -Wpedantic -Werror)
    endif()
endfunction()
