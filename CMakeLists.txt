cmake_minimum_required(VERSION 3.24)
project(GravityDefiedNX LANGUAGES C CXX)

if(NOT SWITCH)
    message(FATAL_ERROR "This top-level build currently targets Nintendo Switch only. Use the upstream project for desktop/Vita builds.")
endif()

if(NOT DEFINED ENV{DEVKITPRO})
    message(FATAL_ERROR "DEVKITPRO is not set. Install devkitPro and the Switch development packages.")
endif()
file(TO_CMAKE_PATH "$ENV{DEVKITPRO}" DEVKITPRO)

find_package(SDL2 REQUIRED CONFIG)
find_package(SDL2_ttf REQUIRED CONFIG)
find_package(SDL2_image REQUIRED CONFIG)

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
target_compile_options(GravityDefied PRIVATE -Wall -Wextra -ffunction-sections -fdata-sections)
target_include_directories(GravityDefied PRIVATE upstream/src)
target_link_options(GravityDefied PRIVATE
    "-specs=${DEVKITPRO}/libnx/switch.specs"
    "-Wl,--gc-sections"
)
target_link_libraries(GravityDefied PRIVATE
    -Wl,--start-group
    SDL2_image::SDL2_image-static
    PNG::PNG
    SDL2_ttf::SDL2_ttf-static
    Freetype::Freetype
    SDL2::SDL2
    GravityDefiedAssets
    z
    bz2
    nx
    -Wl,--end-group
)

find_program(ELF2NRO elf2nro HINTS "${DEVKITPRO}/tools/bin" REQUIRED)
set(NRO_FILE "${CMAKE_BINARY_DIR}/gravity-defied-nx.nro")
add_custom_command(
    OUTPUT "${NRO_FILE}"
    COMMAND "${ELF2NRO}" "$<TARGET_FILE:GravityDefied>" "${NRO_FILE}"
    DEPENDS GravityDefied
    COMMENT "Packaging gravity-defied-nx.nro"
    VERBATIM
)
add_custom_target(nro ALL DEPENDS "${NRO_FILE}")
