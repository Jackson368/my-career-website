import os
from flask import Flask, render_template
from werkzeug.middleware.proxy_fix import ProxyFix

app = Flask(__name__)
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/projects')
def projects():
    projects_list = [
        {
            'title': 'Project One',
            'description': 'Description of your first project',
            'tech': ['Python', 'Flask', 'HTML/CSS']
        },
        {
            'title': 'Project Two',
            'description': 'Description of your second project',
            'tech': ['JavaScript', 'React', 'Node.js']
        },
        {
            'title': 'Project Three',
            'description': 'Description of your third project',
            'tech': ['Python', 'Data Analysis', 'Pandas']
        }
    ]
    return render_template('projects.html', projects=projects_list)

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == '__main__':
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(host='0.0.0.0', port=5000, debug=debug_mode)
