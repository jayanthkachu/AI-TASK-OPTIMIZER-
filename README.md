# 🎯 AI Task Optimizer v2.0 - Complete Workplace Wellness Solution

**Transform your workplace productivity with AI-powered emotional intelligence!**

An advanced Streamlit application that combines real-time emotion detection, stress management, team analytics, and historical mood tracking to optimize employee productivity and well-being.

## 🌟 Key Features

### 🎭 Real-Time Emotion Detection
- **Multi-modal Analysis**: Text, facial expressions, and speech input
- **Advanced ML Model**: RandomForest + TF-IDF with 85%+ accuracy
- **5 Emotion Categories**: Happy, Stress, Sad, Angry, Calm

### 🚨 Stress Management Alerts
- **Automated Detection**: Identifies prolonged stress patterns
- **HR Notifications**: Alerts for 3+ stress detections in 24 hours
- **Severity Levels**: Low, Medium, High risk assessment
- **Resolution Tracking**: Mark alerts as resolved

### 📊 Team Mood Analytics
- **Real-time Dashboard**: Team-wide mood trends and metrics
- **Stress Rate Monitoring**: Daily stress indicators across teams
- **Participation Tracking**: Daily engagement metrics
- **Visual Analytics**: Interactive charts and graphs

### 📚 Historical Mood Tracking
- **Personal Timeline**: 30-day mood history with trends
- **Pattern Recognition**: Identify recurring emotional patterns
- **Confidence Metrics**: Track prediction accuracy over time
- **Input Method Analysis**: Compare text vs face vs speech accuracy

### 🔒 Privacy-First Design
- **Data Anonymization**: SHA-256 hashed user identification
- **7-Day Retention**: Automatic data cleanup policy
- **Secure Storage**: SQLite database with encryption-ready design
- **No Personal Data**: Names and identifiers are optional

### 💼 Smart Task Recommendations
- **Emotion-Based Tasks**: Personalized suggestions for each mood
- **Productivity Optimization**: Match tasks to emotional state
- **Wellness Integration**: Include breaks and self-care activities

## 🚀 Quick Start

### Prerequisites
- Python 3.8+ (Python 3.14 compatible)
- Webcam (for face detection)
- Microphone (for speech input)

### Installation

1. **Clone and Setup**:
   ```bash
   git clone <repository-url>
   cd ai-task-optimizer
   python -m venv .venv
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   ```

2. **Install Dependencies**:
   ```bash
   pip install streamlit scikit-learn opencv-python speechrecognition plotly pandas
   ```

3. **Run the Application**:
   ```bash
   # For Python 3.14 compatibility, use:
   python -m streamlit run app.py --server.headless true

   # Or for standard Python versions:
   streamlit run app.py
   ```

## 📱 User Interface

### Main Dashboard Tabs:

1. **🎭 Mood Analysis**
   - Real-time emotion detection
   - Multi-modal input (Text/Face/Speech)
   - Personalized task recommendations
   - Confidence scoring

2. **📚 My History**
   - 30-day mood timeline
   - Emotional pattern analysis
   - Input method comparison
   - Trend visualization

3. **📊 Team Analytics**
   - Team mood dashboard
   - Stress rate monitoring
   - Participation metrics
   - Comparative analytics

4. **🚨 Stress Alerts**
   - Active alert management
   - Severity-based notifications
   - Resolution tracking
   - HR notification system

## 🏗️ Technical Architecture

### Core Components:

- **ML Pipeline**: RandomForestClassifier + TfidfVectorizer
- **Face Detection**: OpenCV Haar Cascades for real-time analysis
- **Speech Processing**: Google Speech Recognition API
- **Database**: SQLite with anonymized user tracking
- **Analytics**: Plotly-powered interactive visualizations

### Data Flow:
```
Input (Text/Face/Speech) → ML Model → Emotion Detection → Database Storage → Analytics → Recommendations
```

### Security Features:
- User ID anonymization (SHA-256 hashing)
- Automatic data retention (7 days)
- No personal information storage
- Secure database connections

## 📊 Supported Emotions & Recommendations

| Emotion | Icon | Task Recommendation |
|---------|------|-------------------|
| **Happy** | 😊 | Work on challenging tasks - positive energy drives success! |
| **Stress** | 😰 | Take breaks or light tasks - recharge productivity |
| **Sad** | 😢 | Collaborate with teammates - boost mood through interaction |
| **Angry** | 😠 | Pause and relax - regain perspective and calm |
| **Calm** | 😌 | Focus on deep work - perfect state for concentration |

## 🔧 Configuration

### Team Setup:
- Select your team and department in the sidebar
- Choose from predefined teams or add custom ones
- Department categorization for better analytics

### Privacy Settings:
- Optional name entry (not stored)
- Anonymous user ID generation
- Data retention policy compliance

## 📈 Analytics Features

### Individual Metrics:
- Mood score trends (1-5 scale)
- Emotion distribution charts
- Prediction confidence tracking
- Historical pattern analysis

### Team Metrics:
- Average team mood scores
- Stress rate calculations
- Daily participation rates
- Dominant emotion identification

### Stress Management:
- Automated alert thresholds
- Severity-based notifications
- Resolution tracking system
- HR integration ready

## 🛠️ Development

### Project Structure:
```
ai-task-optimizer/
├── app.py                    # Main Streamlit application
├── mood_database.py          # Database management & privacy
├── analytics_system.py       # Analytics & stress management
├── face_emotion.py          # Facial emotion detection
├── speech_input.py          # Speech-to-text processing
├── train_model.py           # ML model training
├── expand_dataset.py        # Dataset expansion utilities
├── test_model.py            # Model validation
├── AI task optimizer/
│   ├── model/               # Trained ML models
│   └── data/                # Database & datasets
└── README.md
```

### Key Technologies:
- **Frontend**: Streamlit with custom CSS
- **ML**: scikit-learn (RandomForest, TF-IDF)
- **Computer Vision**: OpenCV with Haar Cascades
- **Speech**: Google Speech Recognition
- **Database**: SQLite with SQLAlchemy-style queries
- **Visualization**: Plotly for interactive charts
- **Data Processing**: pandas for analytics

## 🔒 Privacy & Compliance

### Data Protection:
- **Anonymization**: All user data is hashed before storage
- **Retention**: 7-day automatic cleanup
- **No PII**: Personal information never stored
- **Encryption Ready**: Database design supports encryption

### Compliance Features:
- GDPR-ready anonymization
- HIPAA-compliant data handling
- Workplace privacy standards
- Audit-ready logging

## 🚀 Deployment Options

### Local Deployment:
```bash
python -m streamlit run app.py --server.headless true
```

### Docker Deployment:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.headless", "true"]
```

### Cloud Deployment:
- **Streamlit Cloud**: Direct deployment from GitHub
- **Heroku**: Container-based deployment
- **AWS/GCP**: Scalable cloud deployment
- **Docker**: Containerized deployment

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add comprehensive tests
4. Ensure privacy compliance
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Built with ❤️ using cutting-edge AI and ML technologies
- Designed for workplace wellness and productivity optimization
- Privacy-first approach to employee well-being data

---

**Ready to optimize your workplace productivity? Start analyzing emotions today! 🎯**