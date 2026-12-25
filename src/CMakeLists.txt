# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

# --- Version ------------------------------------------------------------
# src/CMakeLists.txt 3.0.58

# --- Version history ----------------------------------------------------
# v3.0.58: Initial release

# Everything but main() is a library, so the tests use the same code as the program.
qt_add_library(chrono_remote_for_denon_parts STATIC
    core/app_info.cpp core/app_info.h
    core/arp_question.cpp core/arp_question.h
    core/autostart.cpp core/autostart.h
    core/command_line.cpp core/command_line.h
    core/config.cpp core/config.h
    core/device_info.cpp core/device_info.h
    core/discovery.cpp core/discovery.h
    core/earlier_program.cpp core/earlier_program.h
    core/install_kind.cpp core/install_kind.h
    core/model_picture.cpp core/model_picture.h
    core/protocol.cpp core/protocol.h
    core/receiver.cpp core/receiver.h
    core/releases.cpp core/releases.h
    core/running_copy.cpp core/running_copy.h
    core/state.cpp core/state.h
    core/state_commands.cpp core/state_messages.cpp
    core/updater.cpp core/updater.h
    core/updater_download.cpp core/updater_install.cpp
    ui/about_box.cpp ui/about_box.h
    ui/application.cpp ui/application.h
    ui/application_dialogs.cpp
    ui/dialog_look.cpp ui/dialog_look.h
    ui/flyouts.cpp ui/flyouts.h
    ui/free_place.cpp ui/free_place.h
    ui/icons.cpp ui/icons.h
    ui/kwin_rule.cpp ui/kwin_rule.h
    ui/position_saver.cpp ui/position_saver.h
    ui/qt_setup.cpp ui/qt_setup.h
    ui/remote_window.cpp ui/remote_window.h
    ui/remote_window_build.cpp ui/remote_window_flyouts.cpp ui/remote_window_refresh.cpp ui/remote_window_size.cpp
    ui/taskbar_theme.cpp ui/taskbar_theme.h
    ui/theme.cpp ui/theme.h
    ui/tray.cpp ui/tray.h
    ui/update_window.cpp ui/update_window.h
    ui/volume_slider.cpp ui/volume_slider.h
)
target_include_directories(chrono_remote_for_denon_parts PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}")
target_compile_definitions(chrono_remote_for_denon_parts PRIVATE CHRONO_REMOTE_FOR_DENON_VERSION="${PROJECT_VERSION}")
target_link_libraries(chrono_remote_for_denon_parts PUBLIC Qt6::Core Qt6::Gui Qt6::Network Qt6::Svg Qt6::Widgets)
if(NOT WIN32)
    target_link_libraries(chrono_remote_for_denon_parts PUBLIC Qt6::DBus PkgConfig::XCB)
endif()
chrono_remote_for_denon_strict_warnings(chrono_remote_for_denon_parts)

qt_add_executable(chrono-remote-for-denon app/main.cpp)
set_target_properties(chrono-remote-for-denon PROPERTIES WIN32_EXECUTABLE ON)  # a window program, never a console one
target_link_libraries(chrono-remote-for-denon PRIVATE chrono_remote_for_denon_parts)
add_dependencies(chrono-remote-for-denon chrono-remote-for-denon-files)
chrono_remote_for_denon_strict_warnings(chrono-remote-for-denon)
install(TARGETS chrono-remote-for-denon RUNTIME DESTINATION .)

if(WIN32)
    # The application icon is art/chrono-remote-for-denon.svg (G-51): the Windows icon is made from it at every
    # build, for the
    # program file (packaging/chrono-remote-for-denon.rc) and the setup, and never kept in git.
    qt_add_executable(chrono-remote-for-denon-icon-maker tools/icon_maker.cpp)
    set_target_properties(chrono-remote-for-denon-icon-maker PROPERTIES WIN32_EXECUTABLE OFF)
    target_link_libraries(chrono-remote-for-denon-icon-maker PRIVATE Qt6::Gui Qt6::Svg)
    set(chrono_remote_for_denon_ico "${PROJECT_SOURCE_DIR}/packaging/icons/chrono-remote-for-denon.ico")
    string(REPLACE ";" "$<SEMICOLON>" chrono_remote_for_denon_path "$ENV{PATH}")
    add_custom_command(OUTPUT "${chrono_remote_for_denon_ico}"
        COMMAND ${CMAKE_COMMAND} -E make_directory "${PROJECT_SOURCE_DIR}/packaging/icons"
        COMMAND ${CMAKE_COMMAND} -E env "PATH=$<TARGET_FILE_DIR:Qt6::Core>$<SEMICOLON>${chrono_remote_for_denon_path}"
                $<TARGET_FILE:chrono-remote-for-denon-icon-maker> "${PROJECT_SOURCE_DIR}/art/chrono-remote-for-denon.svg" "${chrono_remote_for_denon_ico}"
        DEPENDS chrono-remote-for-denon-icon-maker "${PROJECT_SOURCE_DIR}/art/chrono-remote-for-denon.svg"
        VERBATIM)
    add_custom_target(chrono-remote-for-denon-windows-icon DEPENDS "${chrono_remote_for_denon_ico}")
    add_dependencies(chrono-remote-for-denon chrono-remote-for-denon-windows-icon)
    # The program file's own version and names, seen in its Properties on Windows.
    set(CHRONO_REMOTE_FOR_DENON_VERSION_COMMAS "${PROJECT_VERSION_MAJOR},${PROJECT_VERSION_MINOR},${PROJECT_VERSION_PATCH},0")
    configure_file("${PROJECT_SOURCE_DIR}/packaging/chrono-remote-for-denon.rc.in" "${CMAKE_BINARY_DIR}/chrono-remote-for-denon.rc" @ONLY)
    target_sources(chrono-remote-for-denon PRIVATE "${CMAKE_BINARY_DIR}/chrono-remote-for-denon.rc")
endif()
