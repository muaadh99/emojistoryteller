# 📚✨ Emoji Story Generator

A Django web application that allows users to create magical stories using emojis and generate AI-powered translations of their emoji sequences.

## 🌟 Features

- **Interactive Emoji Picker**: Choose from various emoji categories
- **Real-time Translation**: Get instant story translations as you build
- **Community Stories**: Browse and share stories with other users
- **Responsive Design**: Works seamlessly on desktop and mobile
- **RESTful API**: Full REST API for all functionality
- **Clean UI**: Modern, accessible interface

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- pip (Python package installer)

### Installation

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd emoji-story-generator
   ```

2. **Create and activate virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   # or if using pyproject.toml
   pip install django djangorestframework django-cors-headers
   ```

4. **Run database migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

6. **Open your browser and navigate to:**
   ```
   http://127.0.0.1:8000/
   ```

## 🏗️ Project Structure

```
emoji_story_project/
├── emoji_story_project/     # Django project settings
│   ├── settings.py         # Project configuration
│   ├── urls.py             # URL routing
│   └── wsgi.py             # WSGI configuration
├── emoji_stories/           # Main Django app
│   ├── models.py           # Database models
│   ├── views.py            # API views and controllers
│   ├── serializers.py      # REST API serializers
│   ├── urls.py             # App URL patterns
│   └── translation_service.py  # Translation logic
├── templates/              # HTML templates
│   └── index.html          # Main application page
├── static/                 # Static files (CSS, JS, images)
├── manage.py               # Django management script
└── requirements.txt        # Python dependencies
```

## 🔧 API Endpoints

### Stories
- `GET /api/stories/` - List all stories (with pagination)
- `POST /api/stories/` - Create a new story
- `GET /api/stories/{id}/` - Get specific story
- `PUT /api/stories/{id}/` - Update a story
- `DELETE /api/stories/{id}/` - Delete a story
- `POST /api/stories/{id}/like/` - Like a story

### Translation
- `POST /api/translate-preview/` - Get translation preview without saving

### Query Parameters
- `?popular=true` - Sort by most liked stories
- `?skip=0&limit=20` - Pagination parameters

## 🎨 Frontend Features

### Story Creation
- Choose emojis from organized categories
- Real-time story preview
- Live translation generation
- Author nickname input

### Community Gallery
- Browse latest and popular stories
- Responsive grid layout
- Story metadata display
- Like functionality

## 🛠️ Development

### Running Tests
```bash
python manage.py test
```

### Creating Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Creating Superuser
```bash
python manage.py createsuperuser
```

### Admin Interface
Access the Django admin at: `http://127.0.0.1:8000/admin/`

## 📝 Environment Variables

Create a `.env` file for environment-specific settings:

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///db.sqlite3
ALLOWED_HOSTS=localhost,127.0.0.1
```

## 🔧 Configuration

### Database
By default, the project uses SQLite. To use PostgreSQL or MySQL:

1. Install the appropriate database driver
2. Update `DATABASES` in `settings.py`
3. Run migrations

### Static Files
For production, configure static file serving:

```python
# settings.py
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
STATICFILES_STORAGE = 'django.contrib.staticfiles.storage.StaticFilesStorage'
```

## 🚀 Deployment

### Production Checklist
- [ ] Set `DEBUG = False`
- [ ] Configure proper `SECRET_KEY`
- [ ] Set up database (PostgreSQL recommended)
- [ ] Configure static file serving
- [ ] Set up proper logging
- [ ] Configure ALLOWED_HOSTS
- [ ] Set up HTTPS

### Docker Deployment
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Built with Django and Django REST Framework
- Emoji translations powered by custom AI service
- UI inspired by modern web design principles

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**Happy Story Creating! 📚✨**