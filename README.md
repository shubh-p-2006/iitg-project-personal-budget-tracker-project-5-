# Finance AI App - Integrated Full-Stack Application

A comprehensive AI-powered personal finance tracker with Flask backend, React web frontend, and React Native mobile app.

## 🏗️ Architecture

```
finance_ai_app/
├── backend/                 # Flask API with ML models
│   ├── routes/             # API endpoints (auth, transactions, analytics)
│   ├── ml/                 # Machine learning models (Prophet, Isolation Forest)
│   ├── utils/              # Helper functions and security
│   ├── tests/              # Backend tests
│   └── app.py              # Main Flask application
├── frontend/
│   ├── web/                # HTML/CSS/JS web frontend
│   │   ├── dashboard.html  # Main dashboard with API integration
│   │   ├── analytics.html  # Analytics page
│   │   ├── transactions.html
│   │   └── recommendations.html
│   └── mobile/             # React Native mobile app
│       ├── App.js          # Main mobile application
│       └── package.json    # Mobile dependencies
├── docs/                   # Documentation
├── data/                   # Sample datasets
└── docker-compose.yml      # Container orchestration
```

## 🚀 Features

### Backend (Flask API)
- **RESTful API** with JWT authentication
- **Machine Learning Models**:
  - Prophet for expense forecasting
  - Isolation Forest for anomaly detection
  - Custom recommendation engine
- **Database**: SQLite (dev) / PostgreSQL (prod)
- **CORS enabled** for cross-origin requests

### Web Frontend
- **Responsive HTML/CSS/JS** with Tailwind CSS
- **Real-time data** via AJAX/Fetch API calls
- **Interactive charts** with Chart.js
- **Dark theme** with modern UI

### Mobile Frontend (React Native)
- **Cross-platform** iOS/Android app
- **Expo framework** for easy development
- **Real-time data** synchronization
- **Native performance** with React Native

## 🛠️ Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+ (for mobile development)
- Docker & Docker Compose (optional)

### Option 1: Docker (Recommended)

```bash
# Clone and start the application
git clone <your-repo-url>
cd finance_ai_app

# Start all services
docker-compose up --build

# Access the application
# Web: http://localhost:5000
# API: http://localhost:5000/api/health
```

### Option 2: Local Development

#### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

#### Web Frontend
```bash
# Backend serves the web frontend at http://localhost:5000
# No additional setup required
```

#### Mobile Frontend
```bash
cd frontend/mobile
npm install
npm start  # Opens Expo DevTools
# Scan QR code with Expo Go app
```

## 📡 API Endpoints

### Authentication
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login

### Transactions
- `GET /api/transactions/list` - List user transactions
- `POST /api/transactions/add` - Add new transaction

### Analytics & ML
- `GET /api/dashboard` - Complete dashboard data
- `GET /api/forecast` - Expense forecasting
- `GET /api/anomalies` - Spending anomalies
- `GET /api/recommendations` - Financial recommendations
- `GET /api/health` - API health check

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the backend directory:

```env
FLASK_ENV=development
JWT_SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///finance.db
API_URL=http://localhost:5000
```

### Mobile App Configuration
Update `frontend/mobile/App.js`:
```javascript
// For Android emulator
const API_BASE_URL = 'http://10.0.2.2:5000';

// For iOS simulator
const API_BASE_URL = 'http://localhost:5000';

// For physical device (replace with your computer's IP)
const API_BASE_URL = 'http://192.168.1.100:5000';
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
python -m pytest tests/
```

### API Testing
```bash
# Test API health
curl http://localhost:5000/api/health

# Test dashboard data
curl http://localhost:5000/api/dashboard
```

## 📱 Mobile Development

### Prerequisites
- Install Expo CLI: `npm install -g @expo/cli`
- Install Expo Go app on your phone

### Development Commands
```bash
cd frontend/mobile

# Start development server
npm start

# Run on specific platform
npm run android
npm run ios
npm run web

# Build for production
npm run build:android
npm run build:ios
```

## 🐳 Docker Deployment

### Production Build
```bash
# Build and run with Docker Compose
docker-compose up --build -d

# View logs
docker-compose logs -f backend

# Stop services
docker-compose down
```

### Custom Configuration
Edit `docker-compose.yml` to:
- Add PostgreSQL database
- Configure Redis caching
- Set up SSL certificates
- Add load balancing

## 🔄 Integration Features

### Real-time Updates
- Web frontend refreshes data every 30 seconds
- Mobile app supports pull-to-refresh
- API endpoints return live data

### Cross-Platform Data Sync
- Same API serves both web and mobile
- JWT tokens for authentication
- Consistent data models

### ML Model Integration
- Prophet forecasting via `/api/forecast`
- Anomaly detection via `/api/anomalies`
- Smart recommendations via `/api/recommendations`

## 📊 Sample Data

The application includes sample data for testing:
- Sample transactions
- Mock ML predictions
- Example recommendations
- Test anomalies

## 🚀 Deployment Options

### Cloud Platforms
- **Heroku**: Use the included `Procfile`
- **Railway**: Deploy with `railway up`
- **Render**: Connect GitHub repository
- **AWS/GCP/Azure**: Use Docker containers

### Environment Setup
1. Set environment variables
2. Configure database (SQLite → PostgreSQL)
3. Set up SSL certificates
4. Configure domain names

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- Check the [docs/](docs/) directory for detailed documentation
- Open an issue for bugs or feature requests
- Review the API documentation in `docs/API_DOCUMENTATION.md`

---

**Built with ❤️ using Flask, React Native, and AI/ML technologies**