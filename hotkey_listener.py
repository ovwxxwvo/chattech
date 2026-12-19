def start_hotkey_listener(hotkey, callback):
    from pynput import keyboard

    listener = keyboard.GlobalHotKeys({hotkey: callback})
    listener.start()
    return listener
