import numpy as np

def create_embedding(landmarks):
    embedding = []

    for lm in landmarks:
        embedding.extend([lm.x, lm.y, lm.z])

    return np.array(embedding)