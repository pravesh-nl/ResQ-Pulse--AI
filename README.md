# 🚨 ResQ Pulse AI

## AI-Powered Emergency Response & Disaster Management Platform

ResQ Pulse AI is an intelligent emergency management system designed to assist citizens, authorities, and rescue teams during disaster situations. It combines AI-powered analysis, real-time incident tracking, and smart classification to improve emergency response efficiency.

The platform helps in reporting emergencies, analyzing incident severity, classifying disaster types, and providing a centralized dashboard for monitoring rescue operations.

---

# ✨ Features

## 🆘 Emergency Reporting System
- Citizens can submit emergency reports.
- Captures incident details for faster response.
- Centralized storage of emergency records.

## 🤖 AI-Based Incident Analysis
- Automatically analyzes emergency information.
- Classifies incidents based on damage and impact.
- Helps prioritize rescue operations.

## 📊 Real-Time Analytics Dashboard
- Live emergency monitoring.
- Incident Classification Matrix.
- Severity Distribution Matrix.
- Priority-based incident analysis.

## 🚨 Priority Management
- Categorizes emergencies into:
  - HIGH
  - MEDIUM
  - LOW

This helps response teams focus on critical situations first.

## 🌐 Multi-Language Support
- Translation support for better accessibility.
- Designed to help users from different regions.

## 🎙️ AI Voice Assistance
- Voice-based emergency interaction support.
- Improves accessibility during stressful situations.

---

# 🏗️ System Architecture

```
Citizen
   |
   ↓
Emergency Report
   |
   ↓
FastAPI Backend
   |
   ├── AI Processing Engine
   |
   ├── Database
   |
   ↓
Next.js Dashboard
   |
   ↓
Rescue Monitoring & Analytics
```

---

# 🛠️ Tech Stack

## Frontend
- Next.js
- React
- TypeScript
- Tailwind CSS
- Chart.js

## Backend
- Python
- FastAPI
- REST APIs

## AI & Data Processing
- Machine Learning based classification
- NLP-based analysis
- AI voice processing

## Database
- SQLite (Development)
- Scalable database support planned

---

# 📂 Project Structure

```
ResQ-Pulse-AI
│
├── backend
│   ├── ai
│   ├── database
│   ├── main.py
│   ├── config.py
│   └── requirements.txt
│
├── frontend
│   ├── components
│   ├── app
│   ├── package.json
│   └── tailwind.config.ts
│
└── README.md
```

---

# ⚙️ Installation & Setup

## 1. Clone Repository

```bash
git clone https://github.com/pravesh-nl/ResQ-Pulse-AI.git
```

Move into project directory:

```bash
cd ResQ-Pulse-AI
```

---

# Backend Setup

Navigate to backend:

```bash
cd backend
```

Create virtual environment:

```bash
python -m venv venv
```

Activate environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run backend:

```bash
uvicorn main:app --reload
```

Backend will run on:

```
http://127.0.0.1:8000
```

---

# Frontend Setup

Open another terminal.

Navigate to frontend:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Run application:

```bash
npm run dev
```

Frontend will run on:

```
http://localhost:3000
```

---

# 🔑 Environment Variables

Create a `.env` file inside backend:

```
API_KEY=your_api_key
DATABASE_URL=your_database_url
```

Do not upload `.env` files to GitHub.

---

# 📊 Dashboard Modules

### Incident Classification Matrix
Analyzes emergency categories and displays incident distribution.

### Severity Distribution Matrix
Shows emergency priority levels and helps identify critical situations.

### Emergency Reports
Displays incoming emergency cases for monitoring and response.

---

# 🚀 Future Improvements

- Real-time GPS location tracking
- Live rescue team coordination
- Integration with government emergency systems
- AI-based disaster prediction
- Mobile application
- Cloud deployment
- Advanced notification system

---

# 🎯 Use Cases

- Natural disaster management
- Accident reporting
- Fire emergencies
- Medical emergencies
- Public safety monitoring
- Disaster response coordination

---

# 👨‍💻 Contributors

## Team ResQ Pulse AI

**Developer:**  
Pravesh Nirmal

---

# 📄 License

This project is developed for educational and innovation purposes.
