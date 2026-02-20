import os
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

GESTURE_PATH = os.path.join(BASE_DIR, "gestures.json")
CONFIG_PATH = os.path.join(BASE_DIR, "config.json")


def load_json(path):
    if not os.path.exists(path):
        return {}
    with open(path, "r") as f:
        return json.load(f)


def save_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=4)


# ==============================
# 🔹 Existing Load Functions (safe)
# ==============================

def load_gestures():
    return load_json(GESTURE_PATH)


def load_config():
    return load_json(CONFIG_PATH)


# ==============================
# 🔹 NEW FEATURE 1
# Preloaded gestures auto ensure
# ==============================

def ensure_preloaded_gestures():
    gestures = load_gestures()
    config = load_config()

    changed = False

    # Example default gestures
  # 63-length dummy embeddings (will match shape)
    default_gestures = {
       "open_palm": [0.1] * 63,
        "fist": [0.5] * 63
    }
    default_config = {
        "open_palm": "volume_up",
        "fist": "volume_down"
    }

    for name in default_gestures:
        if name not in gestures:
            gestures[name] = default_gestures[name]
            changed = True

    for name in default_config:
        if name not in config:
            config[name] = default_config[name]
            changed = True

    if changed:
        save_json(GESTURE_PATH, gestures)
        save_json(CONFIG_PATH, config)


# ==============================
# 🔹 NEW FEATURE 2
# Add new gesture
# ==============================

def add_new_gesture(name, embedding, action):

    gestures = load_gestures()
    config = load_config()

    gestures[name] = embedding
    config[name] = action

    save_json(GESTURE_PATH, gestures)
    save_json(CONFIG_PATH, config)

    print("New gesture added successfully!")


# ==============================
# 🔹 NEW FEATURE 3
# Change action of existing gesture
# ==============================

def update_gesture_action(name, new_action):

    config = load_config()

    if name in config:
        config[name] = new_action
        save_json(CONFIG_PATH, config)
        print("Action updated!")
    else:
        print("Gesture not found!")


def save_gesture(name, embedding):
    gestures = load_gestures()
    gestures[name] = list(embedding)   # numpy → list conversion
    save_json(GESTURE_PATH, gestures)
    print("Gesture embedding saved.")