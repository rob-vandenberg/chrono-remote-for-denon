# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

# --- Version ------------------------------------------------------------
# tests/CMakeLists.txt 3.0.58

# --- Version history ----------------------------------------------------
# v3.0.58: Initial release

qt_add_library(chrono_remote_for_denon_testing STATIC fake_receiver.cpp fake_receiver.h program_test.cpp program_test.h)
target_include_directories(chrono_remote_for_denon_testing PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
target_link_libraries(chrono_remote_for_denon_testing PUBLIC chrono_remote_for_denon_parts Qt6::Test)
chrono_remote_for_denon_strict_warnings(chrono_remote_for_denon_testing)

foreach(name IN ITEMS test_core test_dialogs test_remote test_sound_modes test_updates test_window_look)
    qt_add_executable(${name} ${name}.cpp)
    set_target_properties(${name} PROPERTIES WIN32_EXECUTABLE OFF)
    target_link_libraries(${name} PRIVATE chrono_remote_for_denon_testing)
    add_dependencies(${name} chrono-remote-for-denon-files)
    chrono_remote_for_denon_strict_warnings(${name})
    add_test(NAME ${name} COMMAND ${name})
    set_tests_properties(${name} PROPERTIES TIMEOUT 20)
endforeach()
# These three run many tests that wait for the receiver's own pace, each of a few seconds.
set_tests_properties(test_remote test_sound_modes test_window_look PROPERTIES TIMEOUT 60)
