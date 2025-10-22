# 🚗 Car Services Management System

A modern Django web application for managing car service bookings and customer relationships. Built with a sleek dark theme UI and comprehensive admin dashboard.

![Car Services](https://img.shields.io/badge/Django-4.2+-green) ![Python](https://img.shields.io/badge/Python-3.8+-blue) ![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen)

## 📋 Table of Contents

- [Features](#-features)
- [Screenshots](#-screenshots)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [API Endpoints](#-api-endpoints)
- [Project Structure](#-project-structure)
- [Contributing](#-contributing)
- [License](#-license)

## ✨ Features

### 🔐 Authentication & User Management
- **User Registration & Login**: Secure authentication system
- **Profile Management**: Users can update personal information
- **Car Registration**: Users can register multiple vehicles
- **Session Management**: Secure login/logout functionality

### 🚗 Car Management
- **Vehicle Registration**: Add cars with brand, model, plate number, and year
- **Multiple Cars**: Users can register multiple vehicles
- **Car Details**: Complete vehicle information tracking

### 📋 Order Management
- **Service Booking**: Easy booking system for car services
- **Status Tracking**: Real-time order status updates (Pending, In Progress, Completed, Cancelled)
- **Due Date Management**: Schedule service appointments
- **Order History**: Complete order tracking for users

### 👨‍💼 Admin Dashboard
- **Order Management**: View and manage all customer orders
- **Advanced Filtering**: Filter by date, status, and customer name
- **Service Management**: Add and manage available services
- **Today's Orders**: Quick view of today's appointments
- **WhatsApp Integration**: Direct customer communication

### 🎨 User Interface
- **Modern Dark Theme**: Sleek, professional design
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile
- **Intuitive Navigation**: Easy-to-use interface
- **Real-time Updates**: Dynamic content updates

## 📸 Screenshots

### Home Page
![Home Page](screenshots/home.png)

### Admin Dashboard
![Admin Dashboard](screenshots/admin.png)

### User Profile
![User Profile](screenshots/profile.png)

### Order Booking
![Order Booking](screenshots/booking.png)

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/car-services.git
cd car-services
```

### Step 2: Create Virtual Environment

```bash
# On Windows
python -m venv carEnv
carEnv\Scripts\activate

# On macOS/Linux
python3 -m venv carEnv
source carEnv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Environment Configuration

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DATABASE_URL=sqlite:///db.sqlite3
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Step 5: Database Setup

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser

```bash
python manage.py createsuperuser
```

### Step 7: Run the Development Server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `SECRET_KEY` | Django secret key | Required |
| `DEBUG` | Debug mode | `False` |
| `DATABASE_URL` | Database connection string | `sqlite:///db.sqlite3` |
| `ALLOWED_HOSTS` | Allowed host names | `localhost,127.0.0.1` |

### Database Configuration

The project uses SQLite by default. For production, consider using PostgreSQL:

```python
# settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'car_services_db',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## 📖 Usage

### For Customers

1. **Register/Login**: Create an account or login to existing account
2. **Add Cars**: Register your vehicles in the profile section
3. **Book Service**: Navigate to "Book Service" to create a new order
4. **Track Orders**: View order status and history in your profile
5. **Update Profile**: Modify personal information and car details

### For Administrators

1. **Access Admin Panel**: Navigate to `/useradmin/` (requires admin privileges)
2. **Manage Orders**: View, filter, and update order status
3. **Add Services**: Create new service offerings
4. **Customer Communication**: Use WhatsApp integration for direct contact
5. **Order Analytics**: Monitor today's appointments and overall statistics

### Key Features

- **Order Filtering**: Filter orders by date, status, and customer name
- **Status Updates**: Change order status (Pending → In Progress → Completed)
- **Customer Details**: Access customer information and contact details
- **Service Management**: Add and manage available services

## 🔌 API Endpoints

| Endpoint | Method | Description | Access |
|----------|--------|-------------|--------|
| `/` | GET | Home page | Public |
| `/login/` | GET/POST | User login | Public |
| `/signup/` | GET/POST | User registration | Public |
| `/profile/` | GET | User profile | Authenticated |
| `/add-order/` | GET/POST | Create new order | Authenticated |
| `/cars/` | GET | User's cars | Authenticated |
| `/add-car/` | GET/POST | Add new car | Authenticated |
| `/useradmin/` | GET | Admin dashboard | Admin |
| `/accessOrder/<id>/` | GET/POST | Edit order | Admin |
| `/add-service/` | GET/POST | Add new service | Admin |

## 📁 Project Structure

```
car_services/
├── base/                          # Main Django app
│   ├── migrations/                # Database migrations
│   ├── templates/base/            # HTML templates
│   ├── admin.py                   # Django admin configuration
│   ├── forms.py                   # Form definitions
│   ├── models.py                  # Database models
│   ├── urls.py                    # URL routing
│   ├── views.py                   # Main views
│   ├── views_admin.py             # Admin views
│   ├── views_auth.py              # Authentication views
│   └── views_user.py              # User views
├── car_services/                  # Django project settings
│   ├── settings.py                # Project settings
│   ├── urls.py                    # Main URL configuration
│   └── wsgi.py                    # WSGI configuration
├── static/                        # Static files
│   └── style/
│       └── style.css              # Main stylesheet
├── templates/                     # Base templates
│   ├── main.html                  # Base template
│   └── navbar.html                # Navigation component
├── carEnv/                        # Virtual environment
├── manage.py                      # Django management script
├── db.sqlite3                     # SQLite database
└── README.md                      # This file
```

## 🛠️ Development

### Running Tests

```bash
python manage.py test
```

### Code Style

This project follows PEP 8 Python style guidelines. Use a linter like `flake8`:

```bash
pip install flake8
flake8 .
```

### Database Migrations

When making model changes:

```bash
python manage.py makemigrations
python manage.py migrate
```

### Static Files

For production, collect static files:

```bash
python manage.py collectstatic
```

## 🔧 Customization

### Adding New Services

1. Access the admin panel
2. Navigate to "Add Service"
3. Enter service name and save

### Modifying UI Theme

Edit `static/style/style.css` to customize:
- Color scheme (CSS variables in `:root`)
- Typography
- Layout components
- Responsive breakpoints

### Adding New Features

1. Create new models in `base/models.py`
2. Add corresponding views in appropriate view files
3. Create templates in `base/templates/base/`
4. Update URL patterns in `base/urls.py`

## 🚨 Security Considerations

### Production Deployment

1. **Change SECRET_KEY**: Use environment variables
2. **Disable DEBUG**: Set `DEBUG=False` in production
3. **Use HTTPS**: Configure SSL certificates
4. **Database Security**: Use strong database passwords
5. **Admin Access**: Restrict admin panel access

### Current Security Features

- CSRF protection enabled
- Session-based authentication
- Password validation
- SQL injection protection (Django ORM)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 style guidelines
- Write meaningful commit messages
- Add tests for new features
- Update documentation as needed

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📞 Support

For support and questions:

- **Email**: support@carservices.com
- **WhatsApp**: +1234567890
- **Issues**: [GitHub Issues](https://github.com/yourusername/car-services/issues)

## 🙏 Acknowledgments

- Django Framework
- Font Awesome for icons
- CSS Grid and Flexbox for responsive design
- Django Phone Number Field for phone validation

---

**Made with ❤️ for the automotive industry**

*Last updated: December 2024* 