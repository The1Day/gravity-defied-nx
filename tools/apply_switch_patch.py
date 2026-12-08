from pathlib import Path


def add_change_notice(path, changes):
    file = Path("upstream") / path
    data = file.read_bytes()
    notice = (
        "// Gravity Defied NX — Nintendo Switch port modifications.\n"
        "// Modified by The1Day on 2026-12-08.\n"
        f"// Changes: {changes}\n"
        "// Original upstream copyright and license notices are retained below.\n\n"
    ).encode()
    marker = "// Gravity Defied NX — Nintendo Switch port modifications.".encode("utf-8")
    if marker not in data:
        file.write_bytes(notice + data)

def replace_once(path, old, new):
    file = Path("upstream") / path
    data = file.read_bytes()
    newline = b"\r\n" if b"\r\n" in data else b"\n"
    old = old.replace("\n", newline.decode()).encode()
    new = new.replace("\n", newline.decode()).encode()
    count = data.count(old)
    if count != 1:
        raise SystemExit(f"{path}: expected one match, found {count}")
    file.write_bytes(data.replace(old, new, 1))

replace_once("src/ModsManager.cpp",
"""#ifdef WIN32
#include <libgen.h>
#include <cstring>
#else
#include <unistd.h>
#include <pwd.h>
#endif""",
"""#if defined(WIN32)
#include <libgen.h>
#include <cstring>
#elif !defined(SWITCH_PORT)
#include <unistd.h>
#include <pwd.h>
#endif""")

replace_once("src/ModsManager.cpp",
'    return std::filesystem::path("ux0:data") / "GravityDefied";',
'    return std::filesystem::path("ux0:data") / "GravityDefied";\n#elif defined(SWITCH_PORT)\n    return std::filesystem::path("sdmc:/switch/gravity-defied-nx");')

replace_once("src/rms/RecordStore.cpp",
"""#ifdef WIN32
#include <libgen.h>
#else
#include <unistd.h>
#include <pwd.h>
#endif""",
"""#if defined(WIN32)
#include <libgen.h>
#elif !defined(SWITCH_PORT)
#include <unistd.h>
#include <pwd.h>
#endif""")

replace_once("src/rms/RecordStore.cpp",
'    recordStoreDir = std::filesystem::path("ux0:data") / "GravityDefied" / "Saves";',
'    recordStoreDir = std::filesystem::path("ux0:data") / "GravityDefied" / "Saves";\n#elif defined(SWITCH_PORT)\n    recordStoreDir = std::filesystem::path("sdmc:/switch/gravity-defied-nx") / "Saves";')

replace_once("src/lcdui/CanvasImpl.cpp",
"""#ifdef VITA_PORT
#include "../Micro.h"
#endif""",
"""#if defined(VITA_PORT) || defined(SWITCH_PORT)
#include "../Micro.h"
#endif""")

replace_once("src/lcdui/CanvasImpl.cpp",
"""#ifdef VITA_PORT
    // SDL2 does not generate any joystick events unless a joystick is opened,
    // and on the Vita every button/stick input arrives as joystick input.
    SDL_JoystickEventState(SDL_ENABLE);
    if (SDL_NumJoysticks() > 0) {
        joystick = SDL_JoystickOpen(0);
    }
#endif""",
"""#ifdef VITA_PORT
    // SDL2 does not generate any joystick events unless a joystick is opened,
    // and on the Vita every button/stick input arrives as joystick input.
    SDL_JoystickEventState(SDL_ENABLE);
    if (SDL_NumJoysticks() > 0) {
        joystick = SDL_JoystickOpen(0);
    }
#elif defined(SWITCH_PORT)
    // devkitPro's Switch SDL backend exposes Joy-Con HID input via SDL_Joystick.
    // Stick directions are reported as virtual buttons by this backend.
    SDL_JoystickEventState(SDL_ENABLE);
    if (SDL_NumJoysticks() > 0) {
        joystick = SDL_JoystickOpen(0);
        if (joystick) {
            std::cerr << "Opened Switch controller: " << SDL_JoystickName(joystick)
                      << " (" << SDL_JoystickNumButtons(joystick) << " buttons)" << std::endl;
        } else {
            std::cerr << "Unable to open Switch controller: " << SDL_GetError() << std::endl;
        }
    }
#endif""")

replace_once("src/lcdui/CanvasImpl.cpp",
"""#ifdef VITA_PORT
    if (joystick) {
        SDL_JoystickClose(joystick);
        joystick = nullptr;
    }
#endif""",
"""#ifdef VITA_PORT
    if (joystick) {
        SDL_JoystickClose(joystick);
        joystick = nullptr;
    }
#elif defined(SWITCH_PORT)
    if (joystick) {
        SDL_JoystickClose(joystick);
        joystick = nullptr;
    }
#endif""")

replace_once("src/lcdui/CanvasImpl.cpp",
"""#ifdef VITA_PORT
        case SDL_JOYBUTTONDOWN:
            handleVitaJoyButton(e.jbutton.button, true);
            break;
        case SDL_JOYBUTTONUP:
            handleVitaJoyButton(e.jbutton.button, false);
            break;
        case SDL_JOYAXISMOTION:
            handleVitaJoyAxis(e.jaxis.axis, e.jaxis.value);
            break;
#endif""",
"""#ifdef VITA_PORT
        case SDL_JOYBUTTONDOWN:
            handleVitaJoyButton(e.jbutton.button, true);
            break;
        case SDL_JOYBUTTONUP:
            handleVitaJoyButton(e.jbutton.button, false);
            break;
        case SDL_JOYAXISMOTION:
            handleVitaJoyAxis(e.jaxis.axis, e.jaxis.value);
            break;
#elif defined(SWITCH_PORT)
        case SDL_JOYBUTTONDOWN:
            handleSwitchControllerButton(e.jbutton.button, true);
            break;
        case SDL_JOYBUTTONUP:
            handleSwitchControllerButton(e.jbutton.button, false);
            break;
        case SDL_JOYDEVICEADDED:
            if (!joystick) {
                joystick = SDL_JoystickOpen(e.jdevice.which);
            }
            break;
        case SDL_JOYDEVICEREMOVED:
            if (joystick && SDL_JoystickInstanceID(joystick) == e.jdevice.which) {
                SDL_JoystickClose(joystick);
                joystick = nullptr;
            }
            break;
#endif""")

vita_end = """    }
}
#endif

int CanvasImpl::convertKeyCharToKeyCode"""
switch_methods = """#elif defined(SWITCH_PORT)
void CanvasImpl::sendSwitchKey(int keyCode, bool pressed)
{
    if (pressed) {
        canvas->publicKeyPressed(keyCode);
    } else {
        canvas->publicKeyReleased(keyCode);
    }
}

void CanvasImpl::handleSwitchControllerButton(unsigned button, bool pressed)
{
    // devkitPro SDL Switch button indices: A=0, B=1, X=2, Y=3,
    // ZL=8, ZR=9, PLUS=10, D-pad=12..15, left-stick directions=16..19.
    switch (button) {
    case 0: // A: confirm / accelerate
        sendSwitchKey(Micro::isInGameMenu ? Canvas::Keys::FIRE : Canvas::Keys::UP, pressed);
        break;
    case 1: // B: back / pause
    case 10: // PLUS: pause
        if (pressed) {
            canvas->pressedEsc();
        }
        break;
    case 2: // X: brake
    case 8: // ZL: brake
        if (!Micro::isInGameMenu) {
            sendSwitchKey(Canvas::Keys::DOWN, pressed);
        }
        break;
    case 3: // Y: reverse
        if (!Micro::isInGameMenu) {
            sendSwitchKey(Canvas::Keys::REVERSE, pressed);
        }
        break;
    case 9: // ZR: throttle
        sendSwitchKey(Canvas::Keys::UP, pressed);
        break;
    case 12: // D-pad left
    case 16: // Left stick left
        sendSwitchKey(Canvas::Keys::LEFT, pressed);
        break;
    case 13: // D-pad up
    case 17: // Left stick up
        sendSwitchKey(Canvas::Keys::UP, pressed);
        break;
    case 14: // D-pad right
    case 18: // Left stick right
        sendSwitchKey(Canvas::Keys::RIGHT, pressed);
        break;
    case 15: // D-pad down
    case 19: // Left stick down
        sendSwitchKey(Canvas::Keys::DOWN, pressed);
        break;
    default:
        break;
    }
}
#endif

int CanvasImpl::convertKeyCharToKeyCode"""
replace_once("src/lcdui/CanvasImpl.cpp", vita_end, switch_methods)

replace_once("src/lcdui/CanvasImpl.h",
"""#ifdef VITA_PORT
    void handleVitaJoyButton(unsigned button, bool pressed);
    void handleVitaJoyAxis(unsigned axis, int value);
    void sendVitaKey(int keyCode, bool pressed);
    SDL_Joystick* joystick = nullptr;
    bool stickLeft = false;
    bool stickRight = false;
    bool stickUp = false;
    bool stickDown = false;
#endif""",
"""#ifdef VITA_PORT
    void handleVitaJoyButton(unsigned button, bool pressed);
    void handleVitaJoyAxis(unsigned axis, int value);
    void sendVitaKey(int keyCode, bool pressed);
    SDL_Joystick* joystick = nullptr;
    bool stickLeft = false;
    bool stickRight = false;
    bool stickUp = false;
    bool stickDown = false;
#elif defined(SWITCH_PORT)
    void handleSwitchControllerButton(unsigned button, bool pressed);
    void sendSwitchKey(int keyCode, bool pressed);
    SDL_Joystick* joystick = nullptr;
#endif""")

# GPL-2.0 section 2(a): identify each modified upstream file and date the changes.
add_change_notice(
    "src/ModsManager.cpp",
    "use the Switch SD-card data directory and exclude POSIX-only headers on Switch",
)
add_change_notice(
    "src/rms/RecordStore.cpp",
    "use the Switch SD-card save directory and exclude POSIX-only headers on Switch",
)
add_change_notice(
    "src/lcdui/CanvasImpl.cpp",
    "initialize SDL joystick input and map Switch controller events",
)
add_change_notice(
    "src/lcdui/CanvasImpl.h",
    "declare Switch controller input handlers and joystick state",
)

print("Switch platform changes and GPL change notices applied.")
