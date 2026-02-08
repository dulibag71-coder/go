from fastapi import FastAPI, UploadFile, File, WebSocket, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from app.db import models, database
from app.api import auth
from app.ai.analyzer import GolfSwingAnalyzer
from app.ai.coach import AICoachService
import shutil
import uuid
import os

# Create DB tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="SwingTech AI API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

analyzer = GolfSwingAnalyzer()
coach = AICoachService()

# Include Routers
app.include_router(auth.router, prefix="/auth", tags=["auth"])

@app.get("/")
def read_root():
    return {"message": "Welcome to SwingTech AI API"}

@app.post("/analyze")
async def analyze_swing(
    file: UploadFile = File(...), 
    db: Session = Depends(database.get_db)
):
    # 1. Save File
    file_id = str(uuid.uuid4())
    temp_path = f"uploads/{file_id}_{file.filename}"
    os.makedirs("uploads", exist_ok=True)
    
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # 2. AI Analysis
    analysis_results = analyzer.analyze_video(temp_path)
    
    # 3. AI Coach Feedback
    feedback = await coach.generate_feedback(analysis_results['metrics'])
    
    # 4. Save to DB
    new_video = models.SwingVideo(filename=file.filename, file_path=temp_path)
    db.add(new_video)
    db.commit()
    db.refresh(new_video)
    
    analysis_record = models.AnalysisResult(
        video_id=new_video.id,
        metrics=analysis_results,
        coach_feedback=feedback
    )
    db.add(analysis_record)
    db.commit()
    
    return {
        "video_id": new_video.id,
        "metrics": analysis_results,
        "coach_feedback": feedback
    }

@app.websocket("/ws/live")
async def websocket_live_analysis(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_json()
            # In live mode, we provide fast landmarks check
            # Real-time state detection could be added here
            await websocket.send_json({"status": "tracking", "data": "received"})
    except Exception as e:
        print(f"WS Error: {e}")
    finally:
        await websocket.close()
