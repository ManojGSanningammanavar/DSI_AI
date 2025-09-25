"""
Advanced LLM Chatbot for Campus NeuroTwin
Integrates with campus data to provide intelligent responses
"""

import os
from typing import List, Dict, Any, Optional
from langchain.llms import HuggingFacePipeline
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate
from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
import torch

class CampusAIChatbot:
    def __init__(self):
        self.memory = ConversationBufferMemory()
        self.setup_llm()
        self.setup_campus_context()
    
    def setup_llm(self):
        """Initialize the LLM pipeline with a small, efficient model"""
        try:
            # Use a small, fast model for demo purposes
            model_name = "microsoft/DialoGPT-small"
            
            # Check if CUDA is available
            device = 0 if torch.cuda.is_available() else -1
            
            # Create the pipeline
            self.llm_pipeline = pipeline(
                "text-generation",
                model=model_name,
                tokenizer=model_name,
                device=device,
                max_length=512,
                temperature=0.7,
                do_sample=True,
                pad_token_id=50256
            )
            
            # Wrap with LangChain
            self.llm = HuggingFacePipeline(pipeline=self.llm_pipeline)
            
            # Create conversation chain
            template = """You are the Campus AI Brain for a smart university. You have access to real-time campus data including:
- Student timetables and scheduling conflicts
- Attendance patterns and anomalies  
- Environmental sensors (temperature, humidity, soil moisture, energy usage)
- Campus sustainability metrics

You provide helpful, actionable insights and recommendations. Be concise but informative.

Current conversation:
{history}
Human: {input}
Campus AI Brain:"""

            prompt = PromptTemplate(
                input_variables=["history", "input"],
                template=template
            )
            
            self.conversation = ConversationChain(
                llm=self.llm,
                prompt=prompt,
                memory=self.memory,
                verbose=True
            )
            
            print("✅ LLM initialized successfully!")
            
        except Exception as e:
            print(f"⚠️ Could not initialize LLM: {e}")
            print("💡 Using rule-based fallback responses")
            self.llm = None
            self.conversation = None
    
    def setup_campus_context(self):
        """Set up campus-specific context and knowledge"""
        self.campus_context = {
            "facilities": [
                "Lab Building", "Library", "Cafeteria", 
                "Garden Block A", "Garden Block B"
            ],
            "departments": [
                "Computer Science", "Data Science", "AI Engineering"
            ],
            "room_types": {
                "Room-101": "Computer Lab",
                "Room-102": "Lecture Hall", 
                "Room-103": "AI Lab",
                "Room-104": "Data Science Lab"
            },
            "sustainability_thresholds": {
                "soil_moisture": {"min": 20, "optimal": "20-80%"},
                "energy_usage": {"max": 200, "unit": "kWh"},
                "temperature": {"optimal": "18-28°C"}
            }
        }
    
    def get_response(self, query: str, campus_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate response using LLM or rule-based fallback
        
        Args:
            query: User's question
            campus_data: Current campus data (conflicts, attendance, sensors, etc.)
        
        Returns:
            Dictionary with answer, confidence, and sources
        """
        
        # Enhance query with campus context
        enhanced_query = self.enhance_query_with_context(query, campus_data)
        
        if self.conversation:
            try:
                # Use LLM for response
                response = self.conversation.predict(input=enhanced_query)
                
                # Clean up response
                response = self.clean_llm_response(response)
                
                return {
                    "answer": response,
                    "confidence": 0.85,
                    "sources": ["llm_analysis", "campus_data"],
                    "method": "llm"
                }
            
            except Exception as e:
                print(f"LLM error: {e}")
                # Fall back to rule-based
                return self.get_rule_based_response(query, campus_data)
        
        else:
            # Use rule-based response
            return self.get_rule_based_response(query, campus_data)
    
    def enhance_query_with_context(self, query: str, campus_data: Dict[str, Any]) -> str:
        """Enhance the query with relevant campus data context"""
        
        context_parts = [f"Current campus status:"]
        
        # Add conflict information
        if "conflicts" in campus_data and campus_data["conflicts"]:
            context_parts.append(f"- {len(campus_data['conflicts'])} timetable conflicts detected")
            for conflict in campus_data["conflicts"][:2]:  # First 2 conflicts
                context_parts.append(f"  * {conflict.get('room', 'Unknown')} has scheduling conflict")
        else:
            context_parts.append("- No timetable conflicts")
        
        # Add attendance information
        if "attendance_anomalies" in campus_data and campus_data["attendance_anomalies"]:
            context_parts.append(f"- {len(campus_data['attendance_anomalies'])} attendance anomalies")
        else:
            context_parts.append("- Normal attendance patterns")
        
        # Add eco alerts
        if "eco_alerts" in campus_data and campus_data["eco_alerts"]:
            context_parts.append(f"- {len(campus_data['eco_alerts'])} environmental alerts")
            for alert in campus_data["eco_alerts"][:2]:  # First 2 alerts
                if alert.get('parameter') == 'soil_moisture':
                    context_parts.append(f"  * Garden needs watering (soil moisture: {alert.get('current_value', 'unknown')}%)")
                elif alert.get('parameter') == 'energy_usage':
                    context_parts.append(f"  * High energy usage in {alert.get('location', 'unknown')}")
        else:
            context_parts.append("- All environmental parameters normal")
        
        context = "\\n".join(context_parts)
        enhanced_query = f"{context}\\n\\nUser question: {query}"
        
        return enhanced_query
    
    def clean_llm_response(self, response: str) -> str:
        """Clean and format LLM response"""
        
        # Remove common artifacts
        response = response.strip()
        
        # Remove repetitive patterns
        lines = response.split('\\n')
        cleaned_lines = []
        
        for line in lines:
            line = line.strip()
            if line and not line.startswith('Human:') and not line.startswith('Campus AI Brain:'):
                # Remove if too repetitive
                if len(cleaned_lines) == 0 or line != cleaned_lines[-1]:
                    cleaned_lines.append(line)
        
        result = "\\n".join(cleaned_lines[:3])  # Limit to 3 lines
        
        # Ensure it's not too long
        if len(result) > 300:
            result = result[:297] + "..."
        
        return result if result else "I'm processing your request. Could you please rephrase your question?"
    
    def get_rule_based_response(self, query: str, campus_data: Dict[str, Any]) -> Dict[str, Any]:
        """Fallback rule-based responses"""
        
        query = query.lower()
        
        # Conflict-related queries
        if any(word in query for word in ["conflict", "clash", "schedule", "timetable"]):
            conflicts = campus_data.get("conflicts", [])
            if conflicts:
                response = f"🚨 I detected {len(conflicts)} timetable conflicts. The most critical issue is in {conflicts[0].get('room', 'a classroom')} where multiple courses overlap. I recommend rescheduling to resolve conflicts immediately."
                sources = ["conflict_analysis"]
            else:
                response = "✅ Excellent! No timetable conflicts detected. Your campus scheduling is running optimally."
                sources = ["conflict_analysis"]
            
            return {"answer": response, "confidence": 0.95, "sources": sources, "method": "rule_based"}
        
        # Attendance queries
        elif any(word in query for word in ["attendance", "student", "absent"]):
            anomalies = campus_data.get("attendance_anomalies", [])
            if anomalies:
                response = f"📊 I found {len(anomalies)} attendance anomalies requiring attention. Some students show concerning patterns. I suggest implementing targeted intervention strategies."
                sources = ["attendance_analysis"]
            else:
                response = "📈 Great news! All students are maintaining healthy attendance patterns. No intervention needed."
                sources = ["attendance_analysis"]
            
            return {"answer": response, "confidence": 0.92, "sources": sources, "method": "rule_based"}
        
        # Water/garden queries
        elif any(word in query for word in ["water", "garden", "soil", "moisture", "plant"]):
            eco_alerts = campus_data.get("eco_alerts", [])
            water_alerts = [alert for alert in eco_alerts if alert.get('parameter') == 'soil_moisture']
            
            if water_alerts:
                alert = water_alerts[0]
                response = f"🌱 Immediate action needed! {alert.get('location', 'Garden area')} has critically low soil moisture at {alert.get('current_value', 'unknown')}%. I recommend watering within 2 hours to prevent plant stress."
                sources = ["eco_monitoring"]
            else:
                response = "🌿 Your campus gardens are thriving! All soil moisture levels are within optimal ranges. No watering needed currently."
                sources = ["eco_monitoring"]
            
            return {"answer": response, "confidence": 0.88, "sources": sources, "method": "rule_based"}
        
        # Energy queries
        elif any(word in query for word in ["energy", "power", "electric", "consumption"]):
            eco_alerts = campus_data.get("eco_alerts", [])
            energy_alerts = [alert for alert in eco_alerts if alert.get('parameter') == 'energy_usage']
            
            if energy_alerts:
                alert = energy_alerts[0]
                response = f"⚡ High energy consumption detected in {alert.get('location', 'campus facility')}! Current usage: {alert.get('current_value', 'unknown')} kWh. I suggest investigating HVAC systems and lighting for optimization opportunities."
                sources = ["energy_monitoring"]
            else:
                response = "💡 Excellent energy management! All facilities are operating within optimal consumption ranges. Your sustainability goals are on track."
                sources = ["energy_monitoring"]
            
            return {"answer": response, "confidence": 0.90, "sources": sources, "method": "rule_based"}
        
        # Status/overview queries
        elif any(word in query for word in ["status", "overview", "summary", "report", "today", "campus"]):
            conflicts = len(campus_data.get("conflicts", []))
            anomalies = len(campus_data.get("attendance_anomalies", []))
            alerts = len(campus_data.get("eco_alerts", []))
            
            total_issues = conflicts + anomalies + alerts
            
            if total_issues == 0:
                response = "🎉 Campus status: OPTIMAL! \\n\\n✅ Zero scheduling conflicts\\n✅ Healthy attendance patterns\\n✅ Environmental systems normal\\n\\nYour smart campus is running perfectly!"
            else:
                response = f"🧠 Campus Status Update:\\n\\n📚 Scheduling: {conflicts} conflicts detected\\n👥 Attendance: {anomalies} anomalies found\\n🌱 Environment: {alerts} alerts active\\n\\nOverall assessment: {'Needs attention' if total_issues > 3 else 'Manageable issues'}. I'm monitoring all systems and ready to provide detailed analysis."
            
            return {"answer": response, "confidence": 0.94, "sources": ["comprehensive_analysis"], "method": "rule_based"}
        
        # Default helpful response
        else:
            response = """🤖 I'm your Campus AI Brain! I can assist you with:

📚 **Academic Operations**
• "Any conflicts today?" - Check scheduling conflicts
• "Attendance issues?" - Review student patterns

🌱 **Environmental Monitoring** 
• "Do gardens need water?" - Soil moisture status
• "Energy usage high?" - Consumption analysis

📊 **Campus Overview**
• "What's the status?" - Complete campus health check
• "Any problems?" - Immediate issues requiring attention

What specific aspect of campus operations would you like me to analyze?"""
            
            return {"answer": response, "confidence": 0.85, "sources": ["help_system"], "method": "rule_based"}

# Global chatbot instance
campus_chatbot = CampusAIChatbot()
