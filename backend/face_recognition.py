"""
Face Recognition Attendance System for Campus NeuroTwin
Mock implementation with OpenCV for demonstration
"""

import cv2
import numpy as np
import os
import json
from datetime import datetime
from typing import List, Dict, Any, Optional
import base64
import random

class FaceRecognitionSystem:
    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.known_faces = {}
        self.attendance_records = []
        self.setup_mock_faces()
    
    def setup_mock_faces(self):
        """Set up mock face recognition data for demo"""
        # Mock student face encodings (in real implementation, these would be computed from actual photos)
        self.known_faces = {
            "ST001": {"name": "Alice Johnson", "encoding": np.random.rand(128)},
            "ST002": {"name": "Bob Smith", "encoding": np.random.rand(128)},
            "ST003": {"name": "Carol Williams", "encoding": np.random.rand(128)},
            "ST004": {"name": "David Brown", "encoding": np.random.rand(128)},
            "ST005": {"name": "Emma Davis", "encoding": np.random.rand(128)},
        }
        
        print(f"✅ Face recognition initialized with {len(self.known_faces)} registered students")
    
    def detect_faces_in_image(self, image_path: str) -> List[Dict]:
        """
        Detect and recognize faces in an image
        
        Args:
            image_path: Path to the image file
            
        Returns:
            List of detected students with confidence scores
        """
        try:
            # Read image
            img = cv2.imread(image_path)
            if img is None:
                return []
            
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # Detect faces
            faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)
            
            detected_students = []
            
            for (x, y, w, h) in faces:
                # In a real implementation, we would:
                # 1. Extract face encoding from detected face region
                # 2. Compare with known face encodings
                # 3. Return best match above confidence threshold
                
                # For demo, randomly assign known students
                if len(self.known_faces) > 0:
                    student_id = random.choice(list(self.known_faces.keys()))
                    student_info = self.known_faces[student_id]
                    
                    detected_students.append({
                        "student_id": student_id,
                        "name": student_info["name"],
                        "confidence": random.uniform(0.8, 0.95),
                        "bbox": {"x": int(x), "y": int(y), "width": int(w), "height": int(h)},
                        "timestamp": datetime.now().isoformat()
                    })
            
            return detected_students
            
        except Exception as e:
            print(f"Error in face detection: {e}")
            return []
    
    def process_classroom_image(self, image_path: str, course_id: str, location: str) -> Dict[str, Any]:
        """
        Process classroom image for attendance
        
        Args:
            image_path: Path to classroom image
            course_id: Course identifier
            location: Classroom location
            
        Returns:
            Attendance results
        """
        
        detected_students = self.detect_faces_in_image(image_path)
        
        # Record attendance
        attendance_entry = {
            "timestamp": datetime.now().isoformat(),
            "course_id": course_id,
            "location": location,
            "detected_students": detected_students,
            "total_detected": len(detected_students)
        }
        
        self.attendance_records.append(attendance_entry)
        
        # Mark attendance for each detected student
        for student in detected_students:
            self.mark_attendance(
                student["student_id"], 
                course_id, 
                "Present", 
                location,
                confidence=student["confidence"]
            )
        
        return {
            "success": True,
            "message": f"Processed attendance for {len(detected_students)} students",
            "detected_students": detected_students,
            "course_id": course_id,
            "location": location,
            "processing_time": datetime.now().isoformat()
        }
    
    def mark_attendance(self, student_id: str, course_id: str, status: str, 
                      location: str, confidence: float = 1.0):
        """Mark attendance for a student"""
        
        attendance_record = {
            "student_id": student_id,
            "course_id": course_id,
            "date": datetime.now().strftime("%Y-%m-%d"),
            "timestamp": datetime.now().isoformat(),
            "status": status,
            "location": location,
            "method": "face_recognition",
            "confidence": confidence,
            "location_verified": True  # Assume location is verified via camera position
        }
        
        # In a real system, this would be saved to database
        print(f"✅ Attendance marked: {student_id} - {status} ({confidence:.2f} confidence)")
        
        return attendance_record
    
    def create_mock_classroom_image(self, filename: str = "classroom_demo.jpg"):
        """Create a mock classroom image with detected faces for demo"""
        
        try:
            # Create a simple image with rectangles representing detected faces
            img = np.zeros((480, 640, 3), dtype=np.uint8)
            img.fill(50)  # Dark background
            
            # Add some "faces" (rectangles)
            face_positions = [(100, 100), (300, 150), (500, 120), (200, 300)]
            
            for i, (x, y) in enumerate(face_positions):
                # Draw face rectangle
                cv2.rectangle(img, (x, y), (x+80, y+100), (0, 255, 0), 2)
                
                # Add student label
                if i < len(self.known_faces):
                    student_id = list(self.known_faces.keys())[i]
                    name = self.known_faces[student_id]["name"]
                    cv2.putText(img, name, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Add title
            cv2.putText(img, "Campus NeuroTwin - Live Attendance", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            # Save image
            cv2.imwrite(filename, img)
            print(f"✅ Mock classroom image created: {filename}")
            
            return filename
            
        except Exception as e:
            print(f"Error creating mock image: {e}")
            return None
    
    def get_attendance_analytics(self) -> Dict[str, Any]:
        """Get attendance analytics and insights"""
        
        if not self.attendance_records:
            return {
                "total_sessions": 0,
                "students_detected": 0,
                "average_attendance": 0,
                "insights": ["No attendance data available"]
            }
        
        total_sessions = len(self.attendance_records)
        all_students = []
        
        for record in self.attendance_records:
            all_students.extend([s["student_id"] for s in record["detected_students"]])
        
        unique_students = len(set(all_students))
        average_per_session = len(all_students) / total_sessions if total_sessions > 0 else 0
        
        insights = [
            f"Processed {total_sessions} attendance sessions",
            f"Detected {unique_students} unique students",
            f"Average {average_per_session:.1f} students per session"
        ]
        
        # Add performance insights
        if self.attendance_records:
            recent_session = self.attendance_records[-1]
            high_confidence = sum(1 for s in recent_session["detected_students"] if s["confidence"] > 0.9)
            insights.append(f"Latest session: {high_confidence}/{recent_session['total_detected']} high-confidence detections")
        
        return {
            "total_sessions": total_sessions,
            "students_detected": len(all_students),
            "unique_students": unique_students,
            "average_attendance": average_per_session,
            "insights": insights,
            "last_updated": datetime.now().isoformat()
        }
    
    def simulate_live_attendance(self, course_id: str = "CS101", location: str = "Room-101"):
        """Simulate live attendance capture for demo"""
        
        print(f"🔴 Simulating live attendance capture for {course_id} in {location}")
        
        # Create mock image
        image_file = self.create_mock_classroom_image("live_demo.jpg")
        
        if image_file:
            # Process the image
            result = self.process_classroom_image(image_file, course_id, location)
            
            print(f"✅ Live capture complete: {result['message']}")
            
            return result
        
        return {"success": False, "message": "Failed to capture classroom image"}
    
    def get_demo_data(self):
        """Get demo data for API responses"""
        
        # Simulate some attendance data if none exists
        if not self.attendance_records:
            self.simulate_live_attendance("CS101", "Room-101")
            self.simulate_live_attendance("DS201", "Room-102")
        
        return {
            "system_status": "Active",
            "registered_students": len(self.known_faces),
            "recent_detections": self.attendance_records[-3:] if len(self.attendance_records) >= 3 else self.attendance_records,
            "analytics": self.get_attendance_analytics()
        }

# Global face recognition system instance
face_recognition_system = FaceRecognitionSystem()
