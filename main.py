
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="SignBridge AI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "SignBridge AI Backend is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/recognize")
async def recognize(
    video: UploadFile = File(...),
    sign_language: str = Form(...),
    output_language: str = Form(...)
):
    if not video.content_type or not video.content_type.startswith("video/"):
        raise HTTPException(status_code=400, detail="Please upload a video")

    content = await video.read()

    if len(content) > 100 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="Video exceeds 100MB")

    if not content:
        raise HTTPException(status_code=400, detail="Empty video")

    return {
        "status": "received",
        "message": "Video uploaded successfully. AI recognition model is not connected yet.",
        "text": "",
        "sign_language": sign_language,
        "output_language": output_language
    }
