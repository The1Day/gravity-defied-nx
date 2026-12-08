from pathlib import Path

def replace_once(path, old, new):
    file = Path("upstream") / path
    data = file.read_bytes()
    newline = b"\r\n" if b"\r\n" in data else b"\n"
    old_bytes = old.replace("\n", newline.decode()).encode()
    new_bytes = new.replace("\n", newline.decode()).encode()
    count = data.count(old_bytes)
    if count != 1:
        raise SystemExit(f"{path}: expected one match, found {count}")
    file.write_bytes(data.replace(old_bytes, new_bytes, 1))

# Keep the existing Vita input implementation intact while sharing Micro state.
replace_once(
    "src/lcdui/CanvasImpl.cpp",
    '#ifdef VITA_PORT\n#include "../Micro.h"\n#endif',
    '#if defined(VITA_PORT) || defined(SWITCH_PORT)\n#include "../Micro.h"\n#endif',
)
replace_once(
    "src/lcdui/CanvasImpl.cpp",
    '#ifdef VITA_PORT\n    // SDL2 does not generate any joystick events unless a joystick is opened,\n    // and on the Vita every button/stick input arrives as joystick input.\n    SDL_JoystickEventState(SDL_ENABLE);\n    if (SDL_NumJoysticks() > 0) {\n        joystick = SDL_JoystickOpen(0);\n    }\n#endif',
    '#ifdef VITA_PORT\n    // SDL2 does not generate any joystick events unless a joystick is opened,\n    // and on the Vita every button/stick input arrives as joystick input.\n    SDL_JoystickEventState(SDL_ENABLE);\n    if (SDL_NumJoysticks() > 0) {\n        joystick = SDL_JoystickOpen(0);\n    }\n#elif defined(SWITCH_PORT)\n    // Use SDL\'s standardized game-controller mapping for paired Joy-Cons and Pro Controllers.\n    SDL_GameControllerEventState(SDL_ENABLE);\n    if (SDL_NumJoysticks() > 0 && SDL_IsGameController(0)) {\n        gameController = SDL_GameControllerOpen(0);\n        if (!gameController) {\n            std::cerr << "Unable to open Switch controller: " << SDL_GetError() << std::endl;\n        }\n    }\n#endif',
)
replace_once(
    "src/lcdui/CanvasImpl.cpp",
    '#ifdef VITA_PORT\n    if (joystick) {\n        SDL_JoystickClose(joystick);\n        joystick = nullptr;\n    }\n#endif',
    '#ifdef VITA_PORT\n    if (joystick) {\n        SDL_JoystickClose(joystick);\n        joystick = nullptr;\n    }\n#elif defined(SWITCH_PORT)\n    if (gameController) {\n        SDL_GameControllerClose(gameController);\n        gameController = nullptr;\n    }\n#endif',
)
replace_once(
    "src/lcdui/CanvasImpl.cpp",
    '#ifdef VITA_PORT\n        case SDL_JOYBUTTONDOWN:\n            handleVitaJoyButton(e.jbutton.button, true);\n            break;\n        case SDL_JOYBUTTONUP:\n            handleVitaJoyButton(e.jbutton.button, false);\n            break;\n        case SDL_JOYAXISMOTION:\n            handleVitaJoyAxis(e.jaxis.axis, e.jaxis.value);\n            break;\n#endif',
    '#ifdef VITA_PORT\n        case SDL_JOYBUTTONDOWN:\n            handleVitaJoyButton(e.jbutton.button, true);\n            break;\n        case SDL_JOYBUTTONUP:\n            handleVitaJoyButton(e.jbutton.button, false);\n            break;\n        case SDL_JOYAXISMOTION:\n            handleVitaJoyAxis(e.jaxis.axis, e.jaxis.value);\n            break;\n#elif defined(SWITCH_PORT)\n        case SDL_CONTROLLERBUTTONDOWN:\n            handleSwitchControllerButton(static_cast<SDL_GameControllerButton>(e.cbutton.button), true);\n            break;\n        case SDL_CONTROLLERBUTTONUP:\n            handleSwitchControllerButton(static_cast<SDL_GameControllerButton>(e.cbutton.button), false);\n            break;\n        case SDL_CONTROLLERAXISMOTION:\n            handleSwitchControllerAxis(static_cast<SDL_GameControllerAxis>(e.caxis.axis), e.caxis.value);\n            break;\n        case SDL_CONTROLLERDEVICEADDED:\n            if (!gameController && SDL_IsGameController(e.cdevice.which)) {\n                gameController = SDL_GameControllerOpen(e.cdevice.which);\n            }\n            break;\n        case SDL_CONTROLLERDEVICEREMOVED:\n            if (gameController && SDL_JoystickInstanceID(SDL_GameControllerGetJoystick(gameController)) == e.cdevice.which) {\n                SDL_GameControllerClose(gameController);\n                gameController = nullptr;\n            }\n            break;\n#endif',
)
insert_before = '#endif\n\nint CanvasImpl::convertKeyCharToKeyCode'
switch_methods = '''#elif defined(SWITCH_PORT)
void CanvasImpl::sendSwitchKey(int keyCode, bool pressed)
{
    if (keyCode == 0) {
        return;
    }

    if (pressed) {
        canvas->publicKeyPressed(keyCode);
    } else {
        canvas->publicKeyReleased(keyCode);
    }
}

void CanvasImpl::handleSwitchControllerButton(SDL_GameControllerButton button, bool pressed)
{
    switch (button) {
    case SDL_CONTROLLER_BUTTON_A:
        // A confirms menu items and accelerates during a race.
        sendSwitchKey(Micro::isInGameMenu ? Canvas::Keys::FIRE : Canvas::Keys::UP, pressed);
        break;
    case SDL_CONTROLLER_BUTTON_B:
    case SDL_CONTROLLER_BUTTON_START:
        if (pressed) {
            canvas->pressedEsc();
        }
        break;
    case SDL_CONTROLLER_BUTTON_X:
        if (!Micro::isInGameMenu) {
            sendSwitchKey(Canvas::Keys::DOWN, pressed); // Brake
        }
        break;
    case SDL_CONTROLLER_BUTTON_Y:
        if (!Micro::isInGameMenu) {
            sendSwitchKey(Canvas::Keys::REVERSE, pressed);
        }
        break;
    case SDL_CONTROLLER_BUTTON_DPAD_UP:
        sendSwitchKey(Canvas::Keys::UP, pressed);
        break;
    case SDL_CONTROLLER_BUTTON_DPAD_DOWN:
        sendSwitchKey(Canvas::Keys::DOWN, pressed);
        break;
    case SDL_CONTROLLER_BUTTON_DPAD_LEFT:
        sendSwitchKey(Canvas::Keys::LEFT, pressed);
        break;
    case SDL_CONTROLLER_BUTTON_DPAD_RIGHT:
        sendSwitchKey(Canvas::Keys::RIGHT, pressed);
        break;
    default:
        break;
    }
}

void CanvasImpl::handleSwitchControllerAxis(SDL_GameControllerAxis axis, int value)
{
    constexpr int deadzone = 10000;
    switch (axis) {
    case SDL_CONTROLLER_AXIS_LEFTX: {
        const bool left = value < -deadzone;
        const bool right = value > deadzone;
        if (left != stickLeft) {
            stickLeft = left;
            sendSwitchKey(Canvas::Keys::LEFT, left);
        }
        if (right != stickRight) {
            stickRight = right;
            sendSwitchKey(Canvas::Keys::RIGHT, right);
        }
        break;
    }
    case SDL_CONTROLLER_AXIS_TRIGGERLEFT: {
        const bool pressed = value > deadzone;
        if (pressed != triggerLeft) {
            triggerLeft = pressed;
            sendSwitchKey(Canvas::Keys::DOWN, pressed);
        }
        break;
    }
    case SDL_CONTROLLER_AXIS_TRIGGERRIGHT: {
        const bool pressed = value > deadzone;
        if (pressed != triggerRight) {
            triggerRight = pressed;
            sendSwitchKey(Canvas::Keys::UP, pressed);
        }
        break;
    }
    default:
        break;
    }
}
'''
# Replace the Vita implementation's closing #endif with a Switch branch before it.
vita_end = '''    }
}
#endif

int CanvasImpl::convertKeyCharToKeyCode'''
vita_replacement = '''    }
}
''' + switch_methods + '''#endif

int CanvasImpl::convertKeyCharToKeyCode'''
replace_once("src/lcdui/CanvasImpl.cpp", vita_end, vita_replacement)

replace_once(
    "src/lcdui/CanvasImpl.h",
    '#ifdef VITA_PORT\n    void handleVitaJoyButton(unsigned button, bool pressed);\n    void handleVitaJoyAxis(unsigned axis, int value);\n    void sendVitaKey(int keyCode, bool pressed);\n    SDL_Joystick* joystick = nullptr;\n    bool stickLeft = false;\n    bool stickRight = false;\n    bool stickUp = false;\n    bool stickDown = false;\n#endif',
    '#ifdef VITA_PORT\n    void handleVitaJoyButton(unsigned button, bool pressed);\n    void handleVitaJoyAxis(unsigned axis, int value);\n    void sendVitaKey(int keyCode, bool pressed);\n    SDL_Joystick* joystick = nullptr;\n    bool stickLeft = false;\n    bool stickRight = false;\n    bool stickUp = false;\n    bool stickDown = false;\n#elif defined(SWITCH_PORT)\n    void handleSwitchControllerButton(SDL_GameControllerButton button, bool pressed);\n    void handleSwitchControllerAxis(SDL_GameControllerAxis axis, int value);\n    void sendSwitchKey(int keyCode, bool pressed);\n    SDL_GameController* gameController = nullptr;\n    bool stickLeft = false;\n    bool stickRight = false;\n    bool triggerLeft = false;\n    bool triggerRight = false;\n#endif',
)
print("Switch controller support patch applied.")
