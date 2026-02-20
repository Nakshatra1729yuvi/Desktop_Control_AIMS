import numpy as np
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
GESTURES_PATH = os.path.join(BASE_DIR, "gestures.json")

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def match(embedding):

    if not os.path.exists(GESTURES_PATH):
        return None

    with open(GESTURES_PATH, "r") as f:
        data = json.load(f)

    # Safety: if file empty or wrong format
    if not isinstance(data, dict):
        return None

    best_score = 0
    best_gesture = None

    for name in data:

        stored_embedding = data[name]

        # 🔥 IMPORTANT SAFETY CHECK
        if not isinstance(stored_embedding, list):
            continue

        try:
            stored_embedding = np.array(stored_embedding, dtype=np.float32)
            embedding_np = np.array(embedding, dtype=np.float32)
        except:
            continue

        if stored_embedding.shape != embedding_np.shape:
            continue

        score = cosine_similarity(embedding_np, stored_embedding)

        if score > 0.90 and score > best_score:
            best_score = score
            best_gesture = name

    return best_gesture