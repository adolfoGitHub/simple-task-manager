# Simple Task Manager

A lightweight task management application built with:
- **Python** (Flask)
- **SQLite** (Database)
- **Google OAuth** (Authentication)
- **Bootstrap 5** (Frontend)

---

## Features
✅ User authentication via Google
✅ Create, Read, Update, Delete tasks
✅ Task status tracking (Pending/In Progress/Completed)
✅ Responsive design

---

## Prerequisites
- Python 3.8+
- pip (Python package manager)
- Git
- Google Cloud Platform account (for OAuth)

---

## Installation

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/simple-task-manager.git
cd simple-task-manager

### 2. Set Up Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # Mac/Linux
pip install -r requirements.txt

### 3. Configure Google OAuth
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable "Google Sign-In" API
4. Create OAuth credentials (Web Application type)
5. Add these to your `.env` file:
   ```plaintext
   GOOGLE\_CLIENT\_ID=your-client-id
   GOOGLE\_CLIENT\_SECRET=your-client-secret

### 4. Initialize Database
flask shell
>>> from app import db, create\_app
>>> db.create\_all()
>>> exit()

---

## Running the Application
```bash
source venv/bin/activate
flask run

markdown


Visit `http://localhost:5000` in your browser.

---

## Project Structure
simple-task-manager/
├── app/
│   ├── init.py       # Flask app initialization
│   ├── routes.py         # Main routes
│   ├── models.py         # Database models
│   ├── auth.py           # Google Auth logic
│   └── templates/        # HTML files
│       ├── base.html     # Base template
│       ├── login.html    # Login page
│       └── tasks.html    # Task manager
├── static/               # CSS/JS files
├── .env                  # Environment variables
├── requirements.txt      # Dependencies
└── README.md             # This file

---

## Technologies Used
- [Flask](https://flask.palletsprojects.com/)
- [SQLAlchemy](https://www.sqlalchemy.org/)
- [Flask-Login](https://flask-login.readthedocs.io/)
- [Bootstrap 5](https://getbootstrap.com/)
- [Google OAuth](https://developers.google.com/identity/protocols/oauth2)

---

## License
MIT License - Free to use and modify.

---

## Screenshots

### Login Page
![Login Page](screenshots/login.png)

### Task Manager
![Task Manager](screenshots/tasks.png)

---

## Contributing
Contributions are welcome! Please follow these steps:
1. Fork the repository
2. Create a new branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m 'Add some feature'`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

---

## Support
For issues or questions, please open an issue on [GitHub Issues](https://github.com/your-username/simple-task-manager/issues).

---

---

## Acknowledgments
- [Flask Mega-Tutorial](https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-i-hello-world) by Miguel Grinberg
- [Bootstrap Documentation](https://getbootstrap.com/docs/5.3/getting-started/introduction/)
- [Google OAuth Documentation](https://developers.google.com/identity/protocols/oauth2)

---
