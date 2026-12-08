cmake_minimum_required(VERSION 3.24)
project(GravityDefiedNX LANGUAGES C CXX)

if(NOT SWITCH)
    message(FATAL_ERROR "This top-level build currently targets Nintendo Switch only. Use the upstream project for desktop/Vita builds.")
endif()

if(NOT DEFINED ENV{DEVKITPRO})
    message(FATAL_ERROR "DEVKITPRO is not set. Install devkitPro and the Switch development packages.")
endif()
file(TO_CMAKE_PATH "$ENV{DEVKITPRO}" DEVKITPRO)

# devkitPro ships SDL2 portlibs with pkg-config metadata (not CMake package configs).
# Request static dependency closure because the Switch portlibs are static libraries.
find_package(PkgConfig REQUIRED)
set(PKG_CONFIG_EXECUTABLE "${DEVKITPRO}/portlibs/switch/bin/aarch64-none-elf-pkg-config" CACHE FILEPATH "devkitPro Switch pkg-config wrapper")
pkg_check_modules(SDL2 REQUIRED IMPORTED_TARGET sdl2)
pkg_check_modules(SDL2_TTF REQUIRED IMPORTED_TARGET SDL2_ttf)
pkg_check_modules(SDL2_IMAGE REQUIRED IMPORTED_TARGET SDL2_image)

include(upstream/cmake/CMakeRC.cmake)

set(GD_SOURCES
    upstream/src/utils/Time.cpp
    upstream/src/utils/EmbedFileStream.cpp
    upstream/src/main.cpp
    upstream/src/MathF16.cpp
    upstream/src/GameCanvas.cpp
    upstream/src/GamePhysics.cpp
    upstream/src/TimerOrMotoPartOrMenuElem.cpp
    upstream/src/class_10.cpp
    upstream/src/GameLevel.cpp
    upstream/src/LevelLoader.cpp
    upstream/src/Micro.cpp
    upstream/src/TextRender.cpp
    upstream/src/GameMenu.cpp
    upstream/src/SettingsStringRender.cpp
    upstream/src/MenuManager.cpp
    upstream/src/ModsManager.cpp
    upstream/src/Theme.cpp
    upstream/src/RecordManager.cpp
    upstream/src/Timer.cpp
    upstream/src/lcdui/CanvasImpl.cpp
    upstream/src/lcdui/Canvas.cpp
    upstream/src/lcdui/Graphics.cpp
    upstream/src/lcdui/Image.cpp
    upstream/src/lcdui/Font.cpp
    upstream/src/lcdui/Command.cpp
    upstream/src/lcdui/FontStorage.cpp
    upstream/src/rms/RecordEnumerationImpl.cpp
    upstream/src/rms/RecordStore.cpp
)

cmrc_add_resource_library(GravityDefiedAssets
    NAMESPACE assets
    WHENCE upstream/assets
    upstream/assets/bluearm.png
    upstream/assets/helmet.png
    upstream/assets/sprites.png
    upstream/assets/blueleg.png
    upstream/assets/bluebody.png
    upstream/assets/logo.png
    upstream/assets/fender.png
    upstream/assets/levels.mrg
    upstream/assets/engine.png
    upstream/assets/splash.png
    upstream/assets/raster.png
    upstream/assets/FontSansSerif.ttf
)

add_executable(GravityDefied ${GD_SOURCES})
target_compile_features(GravityDefied PRIVATE cxx_std_17)
target_compile_definitions(GravityDefied PRIVATE SWITCH_PORT __SWITCH__)
target_compile_options(GravityDefied PRIVATE -Wall -Wextra -fexceptions -ffunction-sections -fdata-sections)
target_include_directories(GravityDefied PRIVATE
    upstream/src
    "${DEVKITPRO}/portlibs/switch/include"
)
target_link_options(GravityDefied PRIVATE
    "-Wl,--gc-sections"
)
target_link_libraries(GravityDefied PRIVATE
    -Wl,--start-group
    PkgConfig::SDL2_IMAGE
    PkgConfig::SDL2_TTF
    PkgConfig::SDL2
    GravityDefiedAssets
    nx
    -Wl,--end-group
)

find_program(ELF2NRO elf2nro HINTS "${DEVKITPRO}/tools/bin" REQUIRED)
find_program(NACPTOOL nacptool HINTS "${DEVKITPRO}/tools/bin" REQUIRED)

# Sphaira's forwarder loader expects an NRO ASET section containing both
# the application icon and control.nacp metadata.
set(NRO_FILE "${CMAKE_BINARY_DIR}/gravity-defied-nx.nro")
set(NACP_FILE "${CMAKE_BINARY_DIR}/gravity-defied-nx.nacp")
set(NRO_ICON "${CMAKE_CURRENT_SOURCE_DIR}/patches/icon.jpg")
if(NOT EXISTS "${NRO_ICON}")
    message(FATAL_ERROR "Default NRO icon not found: ${NRO_ICON}")
endif()

add_custom_command(
    OUTPUT "${NRO_FILE}" "${NACP_FILE}"
    COMMAND "${NACPTOOL}" --create "Gravity Defied NX" "The1Day" "0.1.0" "${NACP_FILE}"
    COMMAND "${ELF2NRO}" "$<TARGET_FILE:GravityDefied>" "${NRO_FILE}" "--icon=${NRO_ICON}" "--nacp=${NACP_FILE}"
    DEPENDS GravityDefied
    COMMENT "Packaging Sphaira-compatible gravity-defied-nx.nro (ASET icon + NACP)"
    VERBATIM
)
add_custom_target(nro ALL DEPENDS "${NRO_FILE}")
