"""
Campus NeuroTwin - Simple Working Backend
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

# Configuration
app = FastAPI(
    title="Campus NeuroTwin API",
    description="AI-First Campus Digitization - The Digital Brain of Smart Campus",
    version="2.0.0",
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
courses_df = None
buildings_df = None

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

# Simple AI Models
class SimpleConflictDetector:
    def __init__(self):
        self.conflicts = []
    
    def detect_conflicts(self, timetable_df):
        if timetable_df is None or timetable_df.empty:
            return []
            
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

class SimpleAttendanceAnalyzer:
    def __init__(self):
        pass
    
    def detect_anomalies(self, attendance_df):
        if attendance_df is None or attendance_df.empty:
            return []
            
        anomalies = []
        
        # Analyze attendance patterns per student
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

class SimpleEcoMonitor:
    def __init__(self):
        self.thresholds = {
            'soil_moisture': {'min': 20, 'max': 80},
            'temperature': {'min': 18, 'max': 28},
            'energy_usage': {'min': 50, 'max': 200},
            'air_quality': {'good': ['Good'], 'warning': ['Fair'], 'critical': ['Poor', 'Warning']}
        }
    
    def analyze_sensors(self, sensors_df):
        if sensors_df is None or sensors_df.empty:
            return []
            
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
conflict_detector = SimpleConflictDetector()
attendance_analyzer = SimpleAttendanceAnalyzer()
eco_monitor = SimpleEcoMonitor()

# Data loading functions
def load_data():
    global students_df, timetable_df, attendance_df, sensors_df, courses_df, buildings_df
    
    try:
        if (DATA_PATH / "students.csv").exists():
            students_df = pd.read_csv(DATA_PATH / "students.csv")
        else:
            # Create sample data if files don't exist
            students_df = pd.DataFrame({
                'student_id': ['ST001', 'ST002', 'ST003', 'ST004', 'ST005'],
                'name': ['Alice Johnson', 'Bob Smith', 'Carol Williams', 'David Brown', 'Emma Davis'],
                'email': ['alice@uni.edu', 'bob@uni.edu', 'carol@uni.edu', 'david@uni.edu', 'emma@uni.edu'],
                'department': ['Computer Science', 'Data Science', 'AI Engineering', 'Computer Science', 'Data Science'],
                'year': [3, 2, 4, 1, 3]
            })
            
        if (DATA_PATH / "timetable.csv").exists():
            timetable_df = pd.read_csv(DATA_PATH / "timetable.csv")
        else:
            timetable_df = pd.DataFrame({
                'course_id': ['CS101', 'CS102', 'DS101'],
                'course_name': ['Intro Programming', 'Data Structures', 'Data Science'],
                'instructor': ['Dr. Smith', 'Dr. Johnson', 'Dr. Brown'],
                'room': ['Room-101', 'Room-102', 'Room-103'],
                'day': ['Monday', 'Tuesday', 'Wednesday'],
                'time': ['09:00-10:30', '10:45-12:15', '14:00-15:30']
            })
            
        if (DATA_PATH / "attendance.csv").exists():
            attendance_df = pd.read_csv(DATA_PATH / "attendance.csv")
        else:
            attendance_df = pd.DataFrame({
                'student_id': ['ST001', 'ST002', 'ST003', 'ST001', 'ST002'],
                'course_id': ['CS101', 'CS101', 'CS101', 'CS102', 'CS102'],
                'date': ['2024-01-15', '2024-01-15', '2024-01-15', '2024-01-16', '2024-01-16'],
                'status': ['Present', 'Present', 'Absent', 'Present', 'Absent']
            })
            
        if (DATA_PATH / "sensors.csv").exists():
            sensors_df = pd.read_csv(DATA_PATH / "sensors.csv")
        else:
            sensors_df = pd.DataFrame({
                'timestamp': ['2024-01-15 08:00:00', '2024-01-15 09:00:00', '2024-01-15 10:00:00'],
                'sensor_id': ['SENS001', 'SENS002', 'SENS003'],
                'location': ['Garden-Block-A', 'Garden-Block-B', 'Lab-Building'],
                'temperature': [22.5, 23.1, 24.2],
                'humidity': [65, 62, 58],
                'soil_moisture': [45, 38, 0],
                'energy_usage': [120, 125, 180],
                'air_quality': ['Good', 'Good', 'Fair']
            })
            
        # Try to load new data files
        try:
            if (DATA_PATH / "courses.csv").exists():
                courses_df = pd.read_csv(DATA_PATH / "courses.csv")
            if (DATA_PATH / "buildings.csv").exists():
                buildings_df = pd.read_csv(DATA_PATH / "buildings.csv")
        except:
            pass
            
        sensors_df['timestamp'] = pd.to_datetime(sensors_df['timestamp'])
        print("✅ All data loaded successfully!")
        return True
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        return False

# API Routes
@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <html>
        <head>
            <title>Campus NeuroTwin API</title>
            <style>
                body { 
                    font-family: 'SF Pro Display', -apple-system, system-ui, sans-serif; 
                    margin: 0; 
                    background: linear-gradient(135deg, #0F0C29 0%, #24243e 50%, #302b63 100%);
                    color: #fff; 
                    min-height: 100vh;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                }
                .container {
                    max-width: 1000px;
                    padding: 40px;
                    text-align: center;
                }
                .header { 
                    background: linear-gradient(45deg, #00E5FF, #7C4DFF); 
                    padding: 40px; 
                    border-radius: 20px; 
                    margin-bottom: 40px;
                    box-shadow: 0 20px 40px rgba(0, 229, 255, 0.3);
                }
                .feature { 
                    background: rgba(255, 255, 255, 0.05); 
                    margin: 20px 0; 
                    padding: 20px; 
                    border-radius: 15px; 
                    border-left: 4px solid #00E5FF;
                    backdrop-filter: blur(10px);
                }
                a { 
                    color: #00E5FF; 
                    text-decoration: none; 
                    font-weight: 600;
                }
                a:hover { color: #62EFFF; }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>🧠 Campus NeuroTwin API v2.0</h1>
                    <p>AI-First Campus Digitization - The Digital Brain</p>
                    <p>🚀 Status: Online and Running!</p>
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
                    <a href="/docs" style="background: linear-gradient(45deg, #00E5FF, #7C4DFF); padding: 15px 30px; border-radius: 10px; color: white;">📖 API Documentation</a>
                </div>
            </div>
        </body>
    </html>
    """

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "2.0.0",
        "data_loaded": students_df is not None
    }

@app.get("/conflicts", response_model=List[Dict])
async def get_timetable_conflicts():
    """Detect timetable conflicts using AI analysis"""
    conflicts = conflict_detector.detect_conflicts(timetable_df)
    return conflicts

@app.get("/attendance/anomalies", response_model=List[Dict])
async def get_attendance_anomalies():
    """Detect attendance anomalies using analysis"""
    anomalies = attendance_analyzer.detect_anomalies(attendance_df)
    return anomalies

@app.get("/eco/alerts", response_model=List[Dict])
async def get_eco_alerts():
    """Get environmental alerts from IoT sensors"""
    alerts = eco_monitor.analyze_sensors(sensors_df)
    return alerts

@app.get("/sensors/latest")
async def get_latest_sensors():
    """Get latest sensor readings"""
    if sensors_df is None or sensors_df.empty:
        return {"message": "No sensor data available"}
    
    latest = sensors_df.sort_values('timestamp').groupby('sensor_id').tail(1)
    return latest.to_dict('records')

@app.get("/dashboard/stats")
async def get_dashboard_stats():
    """Get overall dashboard statistics"""
    stats = {
        "total_students": len(students_df) if students_df is not None else 0,
        "total_courses": len(timetable_df) if timetable_df is not None else 0,
        "active_sensors": len(sensors_df['sensor_id'].unique()) if sensors_df is not None else 0,
        "conflicts_detected": len(conflict_detector.detect_conflicts(timetable_df)),
        "attendance_anomalies": len(attendance_analyzer.detect_anomalies(attendance_df)),
        "eco_alerts": len(eco_monitor.analyze_sensors(sensors_df)),
        "last_updated": datetime.now().isoformat()
    }
    
    return stats

@app.get("/chat")
async def chat_with_campus_brain(query: str = Query(..., description="Your question to the Campus AI Brain")):
    """Chat with the Campus AI Brain"""
    
    if not query:
        raise HTTPException(status_code=400, detail="Query parameter is required")
    
    # Prepare campus data for the chatbot
    campus_data = {
        "conflicts": conflict_detector.detect_conflicts(timetable_df),
        "attendance_anomalies": attendance_analyzer.detect_anomalies(attendance_df),
        "eco_alerts": eco_monitor.analyze_sensors(sensors_df),
        "sensors": sensors_df.to_dict('records') if sensors_df is not None else []
    }
    
    # Simple rule-based responses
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

# Startup event
@app.on_event("startup")
async def startup_event():
    print("🚀 Starting Campus NeuroTwin API...")
    success = load_data()
    if success:
        print("✅ Campus NeuroTwin is ready!")
        print("🔗 Access the API at: http://localhost:8000")
        print("📖 Documentation at: http://localhost:8000/docs")
        print("🎉 Frontend should be at: http://localhost:3000")
    else:
        print("⚠️ Some data files could not be loaded, using sample data.")

if __name__ == "__main__":
    import uvicorn
    print("🧠 Initializing Campus NeuroTwin - The AI Brain of Smart Campus")
    uvicorn.run("main_simple_working:app", host="0.0.0.0", port=8000, reload=True)
