# Smart Task Management System

A full-stack task management web application built with Flask, PostgreSQL, Pandas/NumPy, and WebSockets.

## Tech Stack
- **Backend**: Python, Flask, Flask-Login, Flask-SocketIO
- **Database**: PostgreSQL (SQLAlchemy ORM)
- **Analytics**: Pandas & NumPy
- **Real-time**: WebSockets (Socket.IO)
- **Frontend**: HTML, CSS, Jinja2

## Features
- User Registration, Login, Logout
- REST APIs: Add, Update, Delete, Get All Tasks
- Tasks with Title, Description, Priority, Status, Created Date
- Analytics: Total, Completed, Pending, In Progress, Completion %
- Real-time WebSocket notifications on task changes
- Clean responsive UI

## Setup Instructions

### 1. Clone the repo
```bash
git clone https://github.com/your-username/smart-task-manager.git
cd smart-task-manager
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Setup PostgreSQL
Create a database named `task_manager` in PostgreSQL.

### 4. Configure database URL
Edit `config.py` and set your PostgreSQL password.

### 5. Run the app
```bash
python run.py
```
Visit: http://localhost:5000

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/tasks | Get all tasks |
| POST | /api/tasks | Add new task |
| PUT | /api/tasks/<id> | Update task |
| DELETE | /api/tasks/<id> | Delete task |