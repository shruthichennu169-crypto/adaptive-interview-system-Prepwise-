from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from inference.predict import SkillExtractor

app = FastAPI(
    title="PrepWise Skill Extraction API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

print("Loading PrepWise Stage 4 model...")
extractor = SkillExtractor()
print("PrepWise model is ready.")


class ResumeRequest(BaseModel):
    text: str = Field(min_length=1, max_length=100000)


@app.get("/")
def home():
    return {
        "project": "PrepWise",
        "service": "Skill Extraction API",
        "status": "running",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model": "DistilBERT Stage 4",
        "device": "cpu",
    }


@app.post("/extract")
def extract_skills(request: ResumeRequest):
    try:
        result = extractor.predict(request.text)
        return {
            "status": "success",
            **result,
        }
    except Exception as error:
        print("Skill extraction error:", str(error))
        raise HTTPException(
            status_code=500,
            detail="Skill extraction failed.",
        )
