import cv2
import os
import time
import json
from camera import get_landmarks
from embedding import create_embedding
from matcher import match
from actions import execute_action
from gesture_manager import save_gesture
from gesture_manager import ensure_preloaded_gestures

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE_DIR, "config.json")

if not os.path.exists(CONFIG_PATH):
    with open(CONFIG_PATH, "w") as f:
        json.dump({}, f)

# ✅ Ensure default gestures exist
ensure_preloaded_gestures()

cap = cv2.VideoCapture(0)
last_trigger_time = 0
cooldown = 1   # 1 second delay

print("Press S to save new gesture")
print("Press Q to quit")

# Load config once
with open(CONFIG_PATH, "r") as f:
    config = json.load(f)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    landmarks = get_landmarks(frame)

    if landmarks:
        embedding = create_embedding(landmarks)
        gesture = match(embedding)

        if gesture:
            print("Detected:", gesture)

            if gesture in config:
                if time.time() - last_trigger_time > cooldown:
                    execute_action(config[gesture])
                    last_trigger_time = time.time()

    cv2.imshow("Gesture Control", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord("s") and landmarks:
        name = input("Enter gesture name: ")
        action = input("Enter action (volume_up / volume_down / etc): ")

        save_gesture(name, embedding)

        config[name] = action

        with open(CONFIG_PATH, "w") as f:
            json.dump(config, f, indent=4)

        print("Gesture & action saved.")

    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()