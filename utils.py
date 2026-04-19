from PIL import Image
import numpy as np
import io

def load_image(image_bytes):
    return Image.open(io.BytesIO(image_bytes)).convert("RGB")


def cosine_similarity(f1, f2):
    f1 = f1.flatten()
    f2 = f2.flatten()

    # ✅ NORMALIZATION (VERY IMPORTANT)
    f1 = f1 / (np.linalg.norm(f1) + 1e-10)
    f2 = f2 / (np.linalg.norm(f2) + 1e-10)

    score = np.dot(f1, f2)

    # safety clamp
    return float(max(0.0, min(1.0, score)))