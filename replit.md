# My Career Website

## Overview
A professional career portfolio website built with Python Flask. This website showcases personal information, projects, skills, and contact details in a clean, modern design.

**Current State**: Fully functional career website with responsive design, ready for customization and deployment.

## Recent Changes
- **October 7, 2025**: Initial project setup
  - Created Flask application with template-based architecture
  - Implemented four main pages: Home, About, Projects, and Contact
  - Added responsive CSS styling with gradient hero section
  - Configured for Replit environment with ProxyFix middleware
  - Set up deployment configuration with Gunicorn

## Project Architecture

### Tech Stack
- **Backend**: Python 3.11, Flask 3.1.2
- **Production Server**: Gunicorn 23.0.0
- **Templating**: Jinja2
- **Styling**: Custom CSS with responsive design

### File Structure
```
.
├── app.py                  # Main Flask application
├── templates/              # HTML templates
│   ├── base.html          # Base template with navigation
│   ├── index.html         # Home page
│   ├── about.html         # About page
│   ├── projects.html      # Projects showcase
│   └── contact.html       # Contact information
├── static/
│   └── css/
│       └── style.css      # Main stylesheet
├── .gitignore             # Python gitignore
└── replit.md             # This file
```

### Key Features
- **Responsive Design**: Mobile-friendly layout that adapts to all screen sizes
- **Modern UI**: Gradient hero section, card-based layouts, and smooth transitions
- **Template Inheritance**: Uses Jinja2 template inheritance for maintainable code
- **Proxy Support**: Configured with ProxyFix for Replit's proxy environment
- **Production Ready**: Environment-based debug mode and Gunicorn deployment

### Routes
- `/` - Home page with hero section and introduction
- `/about` - About page with skills and experience
- `/projects` - Projects showcase with dynamic content
- `/contact` - Contact information

## Configuration

### Development
- Server runs on `0.0.0.0:5000`
- Debug mode controlled by `FLASK_DEBUG` environment variable (defaults to False)
- Uses Flask development server

### Deployment
- Deployment target: `autoscale` (stateless web application)
- Production server: Gunicorn with port reuse
- Command: `gunicorn --bind=0.0.0.0:$PORT --reuse-port app:app`
- Port is automatically assigned by Replit via `$PORT` environment variable

## Customization Guide

### Adding Your Personal Information
1. **Update Contact Details** (`templates/contact.html`):
   - Replace email, LinkedIn, and GitHub placeholders with your actual links

2. **Customize About Page** (`templates/about.html`):
   - Edit your background description
   - Update skills in the skills grid
   - Add/modify experience items with your work history

3. **Add Your Projects** (`app.py`):
   - Modify the `projects_list` in the `/projects` route
   - Add project titles, descriptions, and technologies used

4. **Personalize Home Page** (`templates/index.html`):
   - Update the hero title and subtitle
   - Modify the introduction text

### Styling Customization
- Edit `static/css/style.css` to change colors, fonts, or layout
- Current color scheme uses blues and purples with dark navigation

## Dependencies
- flask==3.1.2
- gunicorn==23.0.0
- werkzeug==3.1.3
- jinja2==3.1.6

All dependencies are managed via `uv` package manager and stored in `pyproject.toml`.

## Environment Variables
- `FLASK_DEBUG`: Set to 'true' for development mode (default: 'false')
- `PORT`: Automatically set by Replit during deployment (used by Gunicorn)

## Notes
- The website is configured to work with Replit's proxy system
- Static files are served from the `/static` directory
- Templates use Flask's `url_for()` for robust URL generation
