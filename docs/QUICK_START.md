# 🚀 Campus NeuroTwin - Quick Start Guide

## 🎯 Get Up and Running in 10 Minutes

### Prerequisites
- Python 3.8+
- Node.js 16+
- Git

### Option 1: Simple Local Development (Fastest)

1. **Clone and Setup**
```bash
git clone <your-repo>
cd campus-neurotwin
```

2. **Start Backend**
```bash
cd backend
pip install -r requirements.txt
python main.py
```

3. **Start Frontend** (in new terminal)
```bash
cd frontend
npm install
npm start
```

4. **Access Application**
- Dashboard: http://localhost:3000
- API: http://localhost:8000
- Docs: http://localhost:8000/docs

### Option 2: Docker Deployment (Production-Ready)

```bash
cd deployment
chmod +x deploy.sh
./deploy.sh
```

## 🎮 Demo Features to Try

### 1. Academic Intelligence
- Navigate to "Academic Intelligence" tab
- See timetable conflicts detected by AI
- View attendance anomaly alerts
- Click on conflict details for recommendations

### 2. Eco Monitoring  
- Switch to "Eco Monitoring" tab
- View real-time sensor charts
- Check environmental alerts (watering, energy)
- Observe AI-driven sustainability insights

### 3. AI Chatbot
- Click on "AI Assistant" tab or floating bot
- Try these questions:
  - "Any conflicts today?"
  - "Do we need to water the gardens?"  
  - "What's the campus status?"
  - "How's our energy usage?"

### 4. Face Recognition (Advanced)
- Visit: http://localhost:8000/face-recognition/status
- Simulate attendance capture via API

## 🛠️ Hackathon Customization

### Adding Your Data
Replace files in `/data/` folder:
- `students.csv` - Your student database
- `timetable.csv` - Course schedules  
- `attendance.csv` - Attendance records
- `sensors.csv` - IoT sensor data

### Branding
Update in `/frontend/src/App.tsx`:
- Change "Campus NeuroTwin" to your project name
- Update color scheme in theme configuration
- Add your team logo

### API Endpoints
Check `/backend/main.py` for available endpoints:
- `/conflicts` - Timetable conflicts
- `/attendance/anomalies` - Attendance issues
- `/eco/alerts` - Environmental alerts
- `/chat` - AI assistant
- `/dashboard/stats` - Overview statistics

## 🎯 Demo Day Tips

1. **Pre-Demo Checklist**
   - [ ] Services running locally
   - [ ] Data loaded correctly  
   - [ ] Browser tabs ready
   - [ ] Backup screenshots prepared

2. **Demo Flow**
   - Start with dashboard overview
   - Show academic conflicts (impressive AI detection)
   - Demonstrate eco-monitoring (sustainability angle)
   - End with AI chatbot (interactive wow factor)

3. **Talking Points**
   - "First AI-powered campus nervous system"
   - "Graph Neural Networks for conflict detection"
   - "Real-time environmental optimization"
   - "Natural language campus insights"

## 🔧 Troubleshooting

**Backend Issues:**
```bash
# Check if data loaded
curl http://localhost:8000/health

# View logs
python main.py  # Check console output
```

**Frontend Issues:**
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
npm start
```

**Data Issues:**
- Ensure CSV files have correct headers
- Check for data format consistency  
- Verify file paths in backend/main.py

**Chat Not Working:**
- LLM models are optional - system falls back to rule-based responses
- Check console for import errors

## 📊 Scaling for Judges

### For Technical Judges:
- Mention microservices architecture
- Highlight ML model complexity
- Show API documentation
- Discuss scalability features

### For Business Judges:
- Focus on ROI metrics
- Emphasize cost savings
- Show integration capabilities  
- Present market opportunity

### For Academic Judges:
- Highlight student success impact
- Show educational benefits
- Discuss faculty productivity gains
- Present research opportunities

## 🎉 Success Metrics

Your demo is winning if judges see:
- ✅ Real AI-powered insights (not just dashboards)
- ✅ Practical campus problem solving
- ✅ Impressive technical complexity
- ✅ Clear business value
- ✅ Smooth, professional presentation

## 🆘 Emergency Contacts

If something breaks during hackathon:
1. Check GitHub issues/discussions
2. Review troubleshooting section
3. Use backup screenshots/video
4. Focus on concept and impact vs. live demo

---

**Good luck! You've got this! 🏆**

*Remember: Judges care more about problem-solving and innovation than perfect code. Focus on the IMPACT your solution creates.*
