# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>

# --- Version ------------------------------------------------------------
# program_files.cmake 3.0.58

# --- Version history ----------------------------------------------------
# v3.0.58: Initial release

# The files the program reads while it runs, beside the program: the icons, the receiver photos (not in git, so a clone
# from GitHub has none), the fonts and the licence. They are copied into the build folder and installed in the packages.
file(GLOB chrono_remote_for_denon_art CONFIGURE_DEPENDS "${PROJECT_SOURCE_DIR}/art/*.svg")
file(GLOB chrono_remote_for_denon_icons_dark CONFIGURE_DEPENDS "${PROJECT_SOURCE_DIR}/art/icons-dark/*.svg")
file(GLOB chrono_remote_for_denon_icons_light CONFIGURE_DEPENDS "${PROJECT_SOURCE_DIR}/art/icons-light/*.svg")
file(GLOB chrono_remote_for_denon_models CONFIGURE_DEPENDS "${PROJECT_SOURCE_DIR}/art/models/*.png"
     "${PROJECT_SOURCE_DIR}/art/models/*.svg")
file(GLOB chrono_remote_for_denon_fonts CONFIGURE_DEPENDS "${PROJECT_SOURCE_DIR}/fonts/*")

add_custom_target(chrono-remote-for-denon-files ALL)
function(chrono_remote_for_denon_beside_program folder)
    if(ARGN)
        add_custom_command(TARGET chrono-remote-for-denon-files POST_BUILD
            COMMAND ${CMAKE_COMMAND} -E make_directory "${CMAKE_BINARY_DIR}/${folder}"
            COMMAND ${CMAKE_COMMAND} -E copy_if_different ${ARGN} "${CMAKE_BINARY_DIR}/${folder}")
        install(FILES ${ARGN} DESTINATION "${folder}")
    endif()
endfunction()
chrono_remote_for_denon_beside_program(art ${chrono_remote_for_denon_art})
chrono_remote_for_denon_beside_program(art/icons-dark ${chrono_remote_for_denon_icons_dark})
chrono_remote_for_denon_beside_program(art/icons-light ${chrono_remote_for_denon_icons_light})
chrono_remote_for_denon_beside_program(art/models ${chrono_remote_for_denon_models})
chrono_remote_for_denon_beside_program(fonts ${chrono_remote_for_denon_fonts})
chrono_remote_for_denon_beside_program(. "${PROJECT_SOURCE_DIR}/LICENSE")
