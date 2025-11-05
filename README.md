# FarmerHub - Direct Market Access Platform for Farmers

A comprehensive web-based platform connecting farmers directly with buyers, eliminating intermediaries and enabling fair pricing. Built with Python Flask, MySQL, and modern web technologies.

## 🌾 Features

### For Farmers
- **User Registration & Authentication**: Secure account creation with password hashing
- **Product Listing**: Add, edit, and manage agricultural products
- **Real-time Price Updates**: Track and update product prices with history
- **Order Management**: View and manage orders from buyers
- **Farmer Dashboard**: Comprehensive overview of products and sales

### For Buyers
- **Product Browsing**: Search and filter products by category
- **Product Details**: View comprehensive product information with seller details
- **Shopping & Checkout**: Seamless ordering experience
- **Order Tracking**: View all placed orders and their status

### Integrated Features
- **Weather Information**: Real-time weather data for farming decisions
- **Crop Insights**: Expert recommendations for different crops
- **Market Information**: Typical price ranges and market demand data
- **Responsive Design**: Mobile-friendly interface

## 🛠️ Technology Stack

- **Backend**: Python 3.8+ with Flask framework
- **Database**: MySQL with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Authentication**: Flask-Login with password hashing
- **Forms**: Flask-WTF for form validation
- **APIs**: OpenWeatherMap API for weather data

## 📋 Prerequisites

- Python 3.8 or higher
- MySQL Server 5.7 or higher
- pip (Python package manager)

## 🚀 Installation & Setup

### 1. Clone or Download the Project

```bash
cd c:\Users\ganda\Desktop\farmer
```

### 2. Create Virtual Environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Database

Create a `.env` file in the project root:

```env
FLASK_ENV=development
SECRET_KEY=your-secret-key-here-change-in-production
DATABASE_URL=mysql+mysqlconnector://root:password@localhost:3306/farmer_marketplace
WEATHER_API_KEY=your_openweathermap_api_key
```

### 5. Initialize Database

```bash
# Create database
mysql -u root -p
CREATE DATABASE farmer_marketplace;
EXIT;

# Seed with demo data
python run.py
flask seed-db
```

Or run the Flask app to auto-create tables:

```bash
python run.py
```

## 📊 Database Schema

### Users Table
- User authentication and profile information
- Supports both farmer and buyer types

### Products Table
- Product listings with pricing and availability
- Crop details and quality information

### Orders Table
- Buyer orders with delivery information
- Order status tracking

### PriceUpdates Table
- Historical price changes for products
- Tracks reasons for price modifications

### WeatherData & CropInsights Tables
- Cached weather information
- Agricultural recommendations

## 🎯 Demo Credentials

After seeding the database:

**Farmer Account**
- Username: `farmer1`
- Password: `password123`

**Buyer Account**
- Username: `buyer1`
- Password: `password123`

## 📱 Project Structure

```
farmer/
├── app/
│   ├── templates/              # HTML templates
│   │   ├── base.html          # Base template
│   │   ├── index.html         # Home page
│   │   ├── register.html      # Registration
│   │   ├── login.html         # Login page
│   │   ├── products.html      # Product listing
│   │   ├── product_detail.html# Product details
│   │   ├── farmer_dashboard.html
│   │   ├── add_product.html
│   │   ├── edit_product.html
│   │   ├── update_price.html
│   │   ├── checkout.html
│   │   ├── buyer_orders.html
│   │   ├── farmer_orders.html
│   │   ├── weather.html
│   │   ├── crop_insights.html
│   │   ├── profile.html
│   │   └── error pages
│   ├── static/
│   │   ├── css/style.css      # Custom styles
│   │   └── js/script.js       # Client-side scripts
│   ├── models.py              # Database models
│   ├── forms.py               # WTForms definitions
│   ├── services.py            # Business logic services
│   └── __init__.py            # Flask app factory
├── config.py                   # Configuration
├── run.py                      # Main entry point
├── requirements.txt            # Dependencies
└── .env                        # Environment variables
```

## 🔑 Key Features Implementation

### Authentication
- Secure password hashing with Werkzeug
- Session management with Flask-Login
- Role-based access control (Farmer/Buyer)

### Product Management
- CRUD operations for products
- Real-time price tracking
- Product availability management

### Marketplace Features
- Advanced product search and filtering
- Shopping cart and checkout
- Order management system

### External APIs
- Weather API integration for real-time data
- Crop insights database with recommendations

## 🚀 Running the Application

```bash
# From project root with virtual environment activated
python run.py
```

The application will be available at: `http://localhost:5000`

## 📝 API Endpoints

### Public Routes
- `GET /` - Home page
- `GET /products` - Browse products
- `GET /product/<id>` - Product details
- `GET /weather` - Weather page
- `GET /crop-insights` - Crop insights page
- `POST /register` - Register new user
- `POST /login` - User login
- `GET /logout` - User logout

### Farmer Routes (Protected)
- `GET /farmer/dashboard` - Farmer dashboard
- `GET /farmer/add-product` - Add product form
- `POST /farmer/add-product` - Create product
- `GET /farmer/product/<id>/edit` - Edit product
- `POST /farmer/product/<id>/edit` - Update product
- `GET /farmer/product/<id>/update-price` - Update price form
- `POST /farmer/product/<id>/update-price` - Update price
- `POST /farmer/product/<id>/delete` - Delete product
- `GET /farmer/orders` - View orders

### Buyer Routes (Protected)
- `GET /buyer/orders` - View orders
- `GET /buyer/checkout/<id>` - Checkout page
- `POST /buyer/checkout/<id>` - Place order

### API Endpoints
- `GET /api/weather/<city>` - Get weather data (JSON)
- `GET /api/crop-insight/<crop>` - Get crop insights (JSON)

## 🔒 Security Features

- Password hashing with Werkzeug security
- CSRF protection with Flask-WTF
- SQL injection prevention with SQLAlchemy
- Secure session management
- Input validation and sanitization

## 📈 Future Enhancements

- Payment gateway integration
- Real-time notifications
- Advanced analytics dashboard
- Machine learning for price prediction
- Mobile app development
- Multi-language support
- Rating and review system
- Batch order management
- API rate limiting

## 🤝 Contributing

This is a team project for 4 developers. Each team member can work on:
- Backend routes and business logic
- Database schema and ORM models
- Frontend templates and styling
- API integrations and services

## 📄 License

This project is for educational purposes.

## 📞 Support

For issues or questions, please contact the development team.

## 👥 Team Members

- Developer 1: Backend Architecture
- Developer 2: Database & ORM
- Developer 3: Frontend & UI/UX
- Developer 4: API Integration & Testing

---

**FarmerHub** - Empowering Farmers, Enabling Fair Trade 🌾🤝
