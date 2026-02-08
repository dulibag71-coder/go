import cv2
import mediapipe as mp
import numpy as np
import os

class GolfSwingAnalyzer:
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.pose = None

    def _init_pose(self):
        if self.pose is None:
            self.pose = self.mp_pose.Pose(
                static_image_mode=False, 
                model_complexity=1, 
                min_detection_confidence=0.5,
                min_tracking_confidence=0.5
            )

    def analyze_video(self, video_path: str):
        self._init_pose()
        if not os.path.exists(video_path):
            raise FileNotFoundError(f"Video file not found: {video_path}")

        cap = cv2.VideoCapture(video_path)
        frames_landmarks = []
        
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            
            image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = self.pose.process(image)
            
            if results.pose_landmarks:
                # Store nose, shoulders, hips, wrists
                l = results.pose_landmarks.landmark
                # Nose(0), L_Shoulder(11), R_Shoulder(12), L_Hip(23), R_Hip(24), L_Wrist(15), R_Wrist(16)
                frames_landmarks.append({
                    "nose": [l[0].x, l[0].y],
                    "shoulder": [(l[11].x + l[12].x)/2, (l[11].y + l[12].y)/2],
                    "hip": [(l[23].x + l[24].x)/2, (l[23].y + l[24].y)/2],
                    "wrist": [(l[15].x + l[16].x)/2, (l[15].y + l[16].y)/2]
                })
        
        cap.release()
        return self._process_landmarks(frames_landmarks)

    def _process_landmarks(self, frames):
        if not frames:
            return {"error": "No pose detected"}

        # 1. Coordinate Lists
        wrists_y = [f["wrist"][1] for f in frames]
        noses_y = [f["nose"][1] for f in frames]
        noses_x = [f["nose"][0] for f in frames]

        # 2. Stage Detection
        top_idx = int(np.argmin(wrists_y)) # Hand at highest point
        
        # Address is the first stable point where wrist is low
        address_idx = 0 
        
        # Impact: Wrist moving fast past address height post-top
        impact_idx = top_idx + 1
        max_v = 0
        for i in range(top_idx + 1, len(wrists_y)):
            v = abs(wrists_y[i] - wrists_y[i-1])
            if v > max_v:
                max_v = v
                impact_idx = i

        # 3. Metrics Calculation
        # Stability: Standard deviation of head (nose) X during swing
        swing_nose_x = noses_x[address_idx:impact_idx]
        stability_score = max(0, 100 - (np.std(swing_nose_x) * 1000))
        
        # Tempo: Backswing (Top - Address) vs Downswing (Impact - Top)
        backswing_time = top_idx - address_idx
        downswing_time = impact_idx - top_idx
        tempo = backswing_time / (downswing_time + 1e-6)

        return {
            "stages": {
                "address_frame": address_idx,
                "top_frame": top_idx,
                "impact_frame": impact_idx
            },
            "metrics": {
                "stability_score": round(float(stability_score), 1),
                "tempo": round(float(tempo), 2),
                "tempo_label": f"{round(tempo, 1)}:1"
            }
        }
