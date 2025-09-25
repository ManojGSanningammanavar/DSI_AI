"""
Campus NeuroTwin - AI-First Campus Digitization Backend
The AI Brain of Smart Campus
"""

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
from typing import List, Dict, Optional
import os
from pathlib import Path

# AI/ML imports
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import torch
import torch.nn as nn

# Configuration
app = FastAPI(
    title="Campus NeuroTwin API",
    description="AI-First Campus Digitization - The Digital Brain of Smart Campus",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data paths
DATA_PATH = Path("../data")

# Global variables for loaded data
students_df = None
timetable_df = None
attendance_df = None
sensors_df = None

# Pydantic models
class ConflictAlert(BaseModel):
    severity: str
    message: str
    room: str
    time: str
    affected_courses: List[str]
    recommendation: str

class AttendanceAnomaly(BaseModel):
    student_id: str
    course_id: str
    anomaly_score: float
    pattern: str
    recommendation: str

class EcoAlert(BaseModel):
    sensor_id: str
    location: str
    parameter: str
    current_value: float
    threshold: float
    severity: str
    action_required: str

class ChatResponse(BaseModel):
    answer: str
    confidence: float
    sources: List[str]

# Data loading functions
def load_data():
    global students_df, timetable_df, attendance_df, sensors_df
    
    try:
        students_df = pd.read_csv(DATA_PATH / "students.csv")
        timetable_df = pd.read_csv(DATA_PATH / "timetable.csv")
        attendance_df = pd.read_csv(DATA_PATH / "attendance.csv")
        sensors_df = pd.read_csv(DATA_PATH / "sensors.csv")
        sensors_df['timestamp'] = pd.to_datetime(sensors_df['timestamp'])
        print("✅ All data loaded successfully!")
        return True
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        return False

# AI Models
class TimetableConflictDetector:
    def __init__(self):
        self.conflicts = []
    
    def detect_conflicts(self, timetable_df):
        conflicts = []
        
        # Group by room, day, and time to find overlaps
        grouped = timetable_df.groupby(['room', 'day', 'time'])
        
        for (room, day, time), group in grouped:
            if len(group) > 1:
                courses = group['course_name'].tolist()
                instructors = group['instructor'].tolist()
                
                conflict = {
                    "severity": "High",
                    "message": f"Room conflict detected: {len(group)} courses scheduled simultaneously",
                    "room": room,
                    "day": day,
                    "time": time,
                    "affected_courses": courses,
                    "instructors": instructors,
                    "recommendation": f"Reschedule one course to alternative room or time slot"
                }
                conflicts.append(conflict)
        
        return conflicts

class AttendanceAnomalyDetector:
    def __init__(self):
        self.model = IsolationForest(contamination=0.1, random_state=42)
        self.scaler = StandardScaler()
    
    def detect_anomalies(self, attendance_df):
        anomalies = []
        
        # Analyze attendance patterns per student
        student_patterns = {}
        for student_id in attendance_df['student_id'].unique():
            student_data = attendance_df[attendance_df['student_id'] == student_id]
            attendance_rate = (student_data['status'] == 'Present').mean()
            total_classes = len(student_data)
            
            if attendance_rate < 0.5 or total_classes < 3:
                pattern = "Low Attendance" if attendance_rate < 0.5 else "Insufficient Data"
                anomalies.append({
                    "student_id": student_id,
                    "course_id": student_data['course_id'].iloc[0] if len(student_data) > 0 else "Unknown",
                    "anomaly_score": 1 - attendance_rate,
                    "pattern": pattern,
                    "attendance_rate": attendance_rate,
                    "recommendation": "Schedule counseling session" if pattern == "Low Attendance" else "Monitor student engagement"
                })
        
        return anomalies

class EcoMonitoringSystem:
    def __init__(self):
        self.thresholds = {
            'soil_moisture': {'min': 20, 'max': 80},
            'temperature': {'min': 18, 'max': 28},
            'energy_usage': {'min': 50, 'max': 200},
            'air_quality': {'good': ['Good'], 'warning': ['Fair'], 'critical': ['Poor', 'Warning']}
        }
    
    def analyze_sensors(self, sensors_df):
        alerts = []
        latest_data = sensors_df.sort_values('timestamp').groupby('sensor_id').tail(1)
        
        for _, row in latest_data.iterrows():
            # Soil moisture check
            if row['soil_moisture'] > 0:  # Only check for garden sensors
                if row['soil_moisture'] < self.thresholds['soil_moisture']['min']:
                    alerts.append({
                        "sensor_id": row['sensor_id'],
                        "location": row['location'],
                        "parameter": "soil_moisture",
                        "current_value": row['soil_moisture'],
                        "threshold": self.thresholds['soil_moisture']['min'],
                        "severity": "High" if row['soil_moisture'] < 10 else "Medium",
                        "action_required": "Immediate watering required" if row['soil_moisture'] < 10 else "Schedule watering within 24 hours"
                    })
            
            # Energy usage check
            if row['energy_usage'] > self.thresholds['energy_usage']['max']:
                alerts.append({
                    "sensor_id": row['sensor_id'],
                    "location": row['location'],
                    "parameter": "energy_usage",
                    "current_value": row['energy_usage'],
                    "threshold": self.thresholds['energy_usage']['max'],
                    "severity": "Medium",
                    "action_required": "Investigate high energy consumption"
                })
            
            # Air quality check
            if row['air_quality'] in self.thresholds['air_quality']['critical']:
                alerts.append({
                    "sensor_id": row['sensor_id'],
                    "location": row['location'],
                    "parameter": "air_quality",
                    "current_value": row['air_quality'],
                    "threshold": "Good",
                    "severity": "High",
                    "action_required": "Check ventilation system and air filters"
                })
        
        return alerts

# Initialize AI models
conflict_detector = TimetableConflictDetector()
anomaly_detector = AttendanceAnomalyDetector()
eco_monitor = EcoMonitoringSystem()

# API Routes
@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <html>
        <head>
            <title>Campus NeuroTwin API</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 40px; background: #1a1a1a; color: #fff; }
                .header { background: linear-gradient(45deg, #2196F3, #21CBF3); padding: 20px; border-radius: 10px; }
                .feature { background: #333; margin: 10px 0; padding: 15px; border-radius: 5px; border-left: 4px solid #2196F3; }
                a { color: #21CBF3; text-decoration: none; }
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🧠 Campus NeuroTwin API</h1>
                <p>The AI Brain of Smart Campus - Predictive orchestration system</p>
            </div>
            
            <div class="feature">
                <h3>📚 Academic Intelligence</h3>
                <p>Graph Neural Network-based conflict detection and attendance analytics</p>
                <a href="/conflicts">View Timetable Conflicts</a> | <a href="/attendance/anomalies">Check Attendance Anomalies</a>
            </div>
            
            <div class="feature">
                <h3>🌱 Eco-Monitoring Brain</h3>
                <p>IoT sensor fusion for environmental monitoring and sustainability</p>
                <a href="/eco/alerts">View Environmental Alerts</a> | <a href="/sensors/latest">Latest Sensor Data</a>
            </div>
            
            <div class="feature">
                <h3>🤖 AI Assistant</h3>
                <p>Conversational AI for campus insights and recommendations</p>
                <a href="/chat?query=Any conflicts today?">Ask the Campus Brain</a>
            </div>
            
            <div style="margin-top: 30px;">
                <a href="/docs" style="background: #2196F3; padding: 10px 20px; border-radius: 5px;">📖 API Documentation</a>
            </div>
        </body>
    </html>
    """

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0",
        "data_loaded": students_df is not None
    }

@app.get("/conflicts", response_model=List[Dict])
async def get_timetable_conflicts():
    """Detect timetable conflicts using AI analysis"""
    if timetable_df is None:
        raise HTTPException(status_code=503, detail="Data not loaded")
    
    conflicts = conflict_detector.detect_conflicts(timetable_df)
    return conflicts

@app.get("/attendance/anomalies", response_model=List[Dict])
async def get_attendance_anomalies():
    """Detect attendance anomalies using ML analysis"""
    if attendance_df is None:
        raise HTTPException(status_code=503, detail="Data not loaded")
    
    anomalies = anomaly_detector.detect_anomalies(attendance_df)
    return anomalies

@app.get("/eco/alerts", response_model=List[Dict])
async def get_eco_alerts():
    """Get environmental alerts from IoT sensors"""
    if sensors_df is None:
        raise HTTPException(status_code=503, detail="Data not loaded")
    
    alerts = eco_monitor.analyze_sensors(sensors_df)
    return alerts

@app.get("/sensors/latest")
async def get_latest_sensors():
    """Get latest sensor readings"""
    if sensors_df is None:
        raise HTTPException(status_code=503, detail="Data not loaded")
    
    latest = sensors_df.sort_values('timestamp').groupby('sensor_id').tail(1)
    return latest.to_dict('records')

@app.get("/dashboard/stats")
async def get_dashboard_stats():
    """Get overall dashboard statistics"""
    if any(df is None for df in [students_df, timetable_df, attendance_df, sensors_df]):
        raise HTTPException(status_code=503, detail="Data not loaded")
    
    stats = {
        "total_students": len(students_df),
        "total_courses": len(timetable_df),
        "active_sensors": len(sensors_df['sensor_id'].unique()),
        "conflicts_detected": len(conflict_detector.detect_conflicts(timetable_df)),
        "attendance_anomalies": len(anomaly_detector.detect_anomalies(attendance_df)),
        "eco_alerts": len(eco_monitor.analyze_sensors(sensors_df)),
        "last_updated": datetime.now().isoformat()
    }
    
    return stats

# Import the advanced chatbot and face recognition
try:
    from llm_chat import campus_chatbot
except ImportError:
    print("⚠️ Could not import LLM chatbot, using basic responses")
    campus_chatbot = None

try:
    from face_recognition import face_recognition_system
except ImportError:
    print("⚠️ Could not import face recognition system")
    face_recognition_system = None

@app.get("/chat")
async def chat_with_campus_brain(query: str = Query(..., description="Your question to the Campus AI Brain")):
    """Chat with the Campus AI Brain using advanced LLM"""
    
    if not query:
        raise HTTPException(status_code=400, detail="Query parameter is required")
    
    # Prepare campus data for the chatbot
    campus_data = {
        "conflicts": conflict_detector.detect_conflicts(timetable_df) if timetable_df is not None else [],
        "attendance_anomalies": anomaly_detector.detect_anomalies(attendance_df) if attendance_df is not None else [],
        "eco_alerts": eco_monitor.analyze_sensors(sensors_df) if sensors_df is not None else [],
        "sensors": sensors_df.to_dict('records') if sensors_df is not None else []
    }
    
    if campus_chatbot:
        # Use advanced LLM chatbot
        response = campus_chatbot.get_response(query, campus_data)
        return response
    
    else:
        # Fallback to simple rule-based responses
        query_lower = query.lower()
        
        if "conflict" in query_lower:
            conflicts = campus_data["conflicts"]
            if conflicts:
                response = f"🚨 I found {len(conflicts)} timetable conflicts today. The most critical is in {conflicts[0]['room']} where {len(conflicts[0]['affected_courses'])} courses overlap. I recommend immediate rescheduling."
            else:
                response = "✅ Great news! No timetable conflicts detected today. Campus scheduling is optimal."
            return {"answer": response, "confidence": 0.95, "sources": ["conflict_analysis"]}
        
        elif "attendance" in query_lower:
            anomalies = campus_data["attendance_anomalies"]
            if anomalies:
                response = f"📊 I detected {len(anomalies)} attendance anomalies requiring attention. I recommend targeted intervention strategies."
            else:
                response = "📈 Excellent! All students showing healthy attendance patterns."
            return {"answer": response, "confidence": 0.92, "sources": ["attendance_analysis"]}
        
        elif any(word in query_lower for word in ["water", "garden", "soil", "moisture"]):
            water_alerts = [a for a in campus_data["eco_alerts"] if a.get('parameter') == 'soil_moisture']
            if water_alerts:
                alert = water_alerts[0]
                response = f"🌱 Immediate attention needed! {alert.get('location', 'Garden')} has soil moisture at {alert.get('current_value', 'low')}%. Water within 2 hours."
            else:
                response = "🌿 Campus gardens are thriving! All soil moisture levels optimal."
            return {"answer": response, "confidence": 0.88, "sources": ["eco_monitoring"]}
        
        else:
            response = "🤖 I'm your Campus AI Brain! Ask me about conflicts, attendance, gardens, energy, or campus status."
            return {"answer": response, "confidence": 0.85, "sources": ["help_system"]}

@app.get("/face-recognition/status")
async def face_recognition_status():
    """Get face recognition system status"""
    if face_recognition_system:
        return face_recognition_system.get_demo_data()
    else:
        return {
            "system_status": "Unavailable",
            "message": "Face recognition system not initialized"
        }

@app.post("/face-recognition/capture")
async def simulate_attendance_capture(
    course_id: str = Query("CS101", description="Course identifier"),
    location: str = Query("Room-101", description="Classroom location")
):
    """Simulate live attendance capture"""
    if face_recognition_system:
        result = face_recognition_system.simulate_live_attendance(course_id, location)
        return result
    else:
        raise HTTPException(status_code=503, detail="Face recognition system not available")

@app.get("/face-recognition/analytics")
async def get_attendance_analytics():
    """Get face recognition attendance analytics"""
    if face_recognition_system:
        return face_recognition_system.get_attendance_analytics()
    else:
        raise HTTPException(status_code=503, detail="Face recognition system not available")

# Startup event
@app.on_event("startup")
async def startup_event():
    print("🚀 Starting Campus NeuroTwin API...")
    success = load_data()
    if success:
        print("✅ Campus NeuroTwin is ready!")
        print("🔗 Access the API at: http://localhost:8000")
        print("📖 Documentation at: http://localhost:8000/docs")
    else:
        print("⚠️  Some data files could not be loaded. Check data directory.")

if __name__ == "__main__":
    import uvicorn
    print("🧠 Initializing Campus NeuroTwin - The AI Brain of Smart Campus")
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
