from fastapi import FastAPI, UploadFile, File
from fastapi.responses import HTMLResponse, JSONResponse

from cnn_model import CNNFeatureExtractor
from utils import load_image, cosine_similarity

app = FastAPI(title="Marksheet Verification API")

cnn = None

@app.on_event("startup")
def startup():
    global cnn
    cnn = CNNFeatureExtractor()

# ✅ HTML serve
@app.get("/", response_class=HTMLResponse)
def home():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.post("/verify")
async def verify(file1: UploadFile = File(...), file2: UploadFile = File(...)):

    try:
        img1 = load_image(await file1.read())
        img2 = load_image(await file2.read())

        f1 = cnn.extract(img1)
        f2 = cnn.extract(img2)

        score = cosine_similarity(f1, f2)

        print("Similarity Score:", score)

        return {
            "similarity": round(score, 4),
            "verified": bool(score > 0.95)
        }

    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)