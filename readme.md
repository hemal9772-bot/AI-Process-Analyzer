# 🚀 AI-Powered OS Process Performance Analyzer

A real-time system monitoring tool that leverages AI to analyze process performance, identify bottlenecks, suggest optimizations, and forecast future resource requirements.

## ✨ Features

- 🔍 **Real-Time Monitoring** - Track CPU, memory, disk usage, and active processes
- 🤖 **AI-Powered Analysis** - Intelligent bottleneck detection and severity classification
- 💡 **Smart Recommendations** - Get actionable optimization suggestions
- 📊 **Resource Forecasting** - Predict future resource requirements
- 🎨 **Beautiful UI** - Modern glassmorphism design with gradient backgrounds
- ⚡ **Live Updates** - Auto-refresh every 3 seconds
- 📈 **Trend Analysis** - Historical process performance tracking


## 🏗️ Architecture

```
process-analyzer/
├── backend/               # Flask REST API
│   ├── app.py            # Main application
│   ├── requirements.txt  # Python dependencies
│   └── venv/             # Virtual environment
│
├── frontend/             # React application
│   ├── public/
│   ├── src/
│   │   ├── App.jsx       # Main component
│   │   ├── App.css       # Styles
│   │   └── index.js      # Entry point
│   ├── package.json
│   └── node_modules/
│
└── README.md
```

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** - [Download](https://www.python.org/downloads/)
- **Node.js 16+** - [Download](https://nodejs.org/)
- **npm** (comes with Node.js)
- **VS Code** (recommended) - [Download](https://code.visualstudio.com/)
- **Anthropic API Key** (optional for AI features) - [Get Key](https://console.anthropic.com/)

## 🚀 Quick Start

### 1. Clone or Create Project

```bash
mkdir process-analyzer
cd process-analyzer
```

### 2. Backend Setup

```bash
# Create and navigate to backend
mkdir backend
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # Mac/Linux
# venv\Scripts\activate   # Windows

# Create requirements.txt
cat > requirements.txt << EOF
flask==3.0.0
flask-cors==4.0.0
psutil==5.9.6
anthropic==0.39.0
EOF

# Install dependencies
pip install -r requirements.txt

# Set API key (optional)
export ANTHROPIC_API_KEY=your_api_key_here  # Mac/Linux
# set ANTHROPIC_API_KEY=your_api_key_here   # Windows

# Run the server
python app.py
```

The backend should now be running at `http://localhost:5000`

### 3. Frontend Setup

Open a **new terminal** window:

```bash
# Navigate to project root
cd ..

# Create React app
npx create-react-app frontend
cd frontend

# Install dependencies
npm install lucide-react

# Copy the App.jsx and App.css files

# Start development server
npm start
```

The frontend should now be running at `http://localhost:3000`

## 🔧 Configuration

### Backend Configuration

Edit `backend/app.py` to customize:

```python
# Change port
app.run(debug=True, host='0.0.0.0', port=5000)

# Adjust process history length
MAX_HISTORY = 20  # Number of CPU samples to store

# Modify refresh interval in frontend
```

### Frontend Configuration

Edit `frontend/src/App.jsx`:

```javascript
// API endpoint
const API_BASE_URL = 'http://localhost:5000';

// Refresh interval (milliseconds)
intervalRef.current = setInterval(fetchProcesses, 3000);
```

## 📡 API Endpoints

### GET `/health`
Health check endpoint

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-12-01T10:30:00"
}
```

### GET `/api/processes`
Get current system processes and stats

**Response:**
```json
{
  "success": true,
  "processes": [
    {
      "pid": 1234,
      "name": "chrome.exe",
      "cpu": 45.2,
      "memory": 512.5,
      "threads": 12,
      "uptime": 3600,
      "history": [40.1, 42.3, 45.2]
    }
  ],
  "system": {
    "cpu": { "percent": 35.5, "count": 8 },
    "memory": { "percent": 65.2, "total": 16.0, "used": 10.4 },
    "disk": { "percent": 55.0, "total": 500.0, "used": 275.0 }
  }
}
```

### POST `/api/analyze`
Analyze processes for bottlenecks

**Request:**
```json
{
  "processes": [...]
}
```

**Response:**
```json
{
  "success": true,
  "analysis": {
    "bottlenecks": [
      {
        "process": "chrome.exe",
        "pid": 1234,
        "severity": "Critical",
        "issue": "Very high CPU usage: 85.5%"
      }
    ],
    "optimizations": [
      {
        "process": "chrome.exe",
        "recommendation": "Consider closing unused tabs or limiting extensions"
      }
    ],
    "systemHealth": "System health is Fair. Average CPU: 65.5%",
    "predictedIssues": ["Monitor high CPU processes"]
  }
}
```

### POST `/api/forecast`
Forecast future resource requirements

**Request:**
```json
{
  "processes": [...]
}
```

**Response:**
```json
{
  "success": true,
  "forecast": {
    "cpuForecast": "3 processes showing increasing trends",
    "memoryForecast": "Memory usage appears stable",
    "recommendations": [
      "Monitor processes with increasing CPU usage",
      "Consider optimization for high-resource processes"
    ],
    "confidence": "Medium",
    "riskLevel": "Low"
  }
}
```

## 🛠️ Development

### Running Tests

```bash
# Backend tests
cd backend
python -m pytest

# Frontend tests
cd frontend
npm test
```

### Building for Production

```bash
# Build frontend
cd frontend
npm run build

# The build folder can be served by any static server
```

### Docker Deployment (Optional)

Create `Dockerfile`:

```dockerfile
# Backend
FROM python:3.9-slim
WORKDIR /app
COPY backend/requirements.txt .
RUN pip install -r requirements.txt
COPY backend/ .
CMD ["python", "app.py"]
```

```bash
docker build -t process-analyzer-backend .
docker run -p 5000:5000 process-analyzer-backend
```

## 📊 Usage

1. **Start Monitoring**: Click the "Start Monitoring" button
2. **View Processes**: See real-time process information in the table
3. **Check System Stats**: Monitor CPU, Memory, and Disk usage at the top
4. **Review Analysis**: AI-powered bottleneck detection in the left panel
5. **View Forecast**: Resource predictions in the right panel
6. **Stop Monitoring**: Click "Stop Monitoring" to pause updates

## 🎯 Key Metrics

| Metric | Description | Threshold |
|--------|-------------|-----------|
| CPU Usage | Process CPU utilization | >70% Critical, >40% Warning |
| Memory | RAM consumption in MB | System-dependent |
| Threads | Number of active threads | Informational |
| Disk | Disk space utilization | >90% Critical |

## 🐛 Troubleshooting

### Backend Issues

**"Module not found" error:**
```bash
pip install --upgrade -r requirements.txt
```

**"Permission denied" for psutil:**
```bash
# Mac/Linux
sudo python app.py

# Windows
# Run VS Code as Administrator
```

**Port 5000 already in use:**
```bash
# Find and kill process
lsof -ti:5000 | xargs kill -9  # Mac/Linux
netstat -ano | findstr :5000   # Windows
```

### Frontend Issues

**CORS errors:**
- Ensure Flask-CORS is installed: `pip install flask-cors`
- Verify `CORS(app)` is in `app.py`

**Cannot connect to backend:**
```bash
# Test backend directly
curl http://localhost:5000/health

# Check if backend is running
ps aux | grep python  # Mac/Linux
tasklist | findstr python  # Windows
```

**Build errors:**
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```

## 🔐 Security Notes

- Never commit API keys to version control
- Use environment variables for sensitive data
- Implement rate limiting in production
- Use HTTPS in production environments
- Validate and sanitize all user inputs

### .gitignore

```gitignore
# Python
venv/
__pycache__/
*.pyc
.env

# Node
node_modules/
build/
.env.local

# IDE
.vscode/
.idea/

# OS
.DS_Store
Thumbs.db
```

## 📈 Performance Optimization

- **Backend**: Use Gunicorn/uWSGI for production
- **Frontend**: Enable React production build
- **Caching**: Implement Redis for process history
- **Database**: Use PostgreSQL for long-term storage
- **CDN**: Serve static assets via CDN

## 🚀 Deployment

### Heroku (Backend)

```bash
# Create Procfile
echo "web: gunicorn app:app" > Procfile

# Deploy
heroku create process-analyzer-api
git push heroku main
```

### Vercel (Frontend)

```bash
cd frontend
npm run build
vercel --prod
```

### AWS EC2

```bash
# SSH to instance
ssh -i key.pem ubuntu@ec2-instance

# Clone and setup
git clone repo
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 for Python code
- Use ESLint for JavaScript code
- Write unit tests for new features
- Update documentation as needed
- Keep commits atomic and descriptive

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Flask** - Lightweight web framework
- **React** - UI library
- **psutil** - Cross-platform process monitoring
- **Anthropic Claude** - AI analysis
- **Lucide React** - Beautiful icons

## 📧 Contact

- **Author**: Your Name
- **Email**: your.email@example.com
- **GitHub**: [@yourusername](https://github.com/yourusername)
- **Project Link**: [https://github.com/yourusername/process-analyzer](https://github.com/yourusername/process-analyzer)

## 🗺️ Roadmap

- [ ] Add user authentication
- [ ] Implement database storage for historical data
- [ ] Create alert system (email/SMS notifications)
- [ ] Add process kill functionality
- [ ] Build Docker containers
- [ ] Create mobile app version
- [ ] Add multi-server monitoring
- [ ] Implement custom dashboards
- [ ] Add export functionality (CSV, PDF)
- [ ] Create REST API documentation with Swagger

## 📚 Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [React Documentation](https://react.dev/)
- [psutil Documentation](https://psutil.readthedocs.io/)
- [Anthropic API Docs](https://docs.anthropic.com/)
- [System Monitoring Best Practices](https://www.brendangregg.com/)

---

**Made by [Hemal Nanguru & Saksham]**

**⭐ Star this repo if you find it helpful!**
