# Smart Task Management System

A Python-based web application for managing tasks with real-time updates and analytics.

## Features
- **Authentication**: User Registration, Login, and Logout.
- **Task Management**: Full CRUD operations for tasks (Title, Description, Priority, Status).
- **Analytics Dashboard**: Real-time stats (Total, Completed, Pending tasks, Completion %) using Pandas & NumPy.
- **Real-time Updates**: WebSockets (Flask-SocketIO) for instant UI updates.
- **Premium UI**: Modern, glassmorphic design with a responsive layout.

## Technologies Used
- **Backend**: Python, Flask, Flask-SQLAlchemy, Flask-SocketIO
- **Database**: PostgreSQL
- **Analytics**: Pandas, NumPy
- **Frontend**: HTML5, Vanilla CSS3 (Glassmorphism), JavaScript

## Setup Instructions

### 1. Prerequisites
- Python 3.8+
- PostgreSQL installed and running

### 2. Database Configuration
Create a database named `task_manager` in PostgreSQL:
```sql
CREATE DATABASE task_manager;
```

### 3. Installation
1. Clone the repository or extract the files.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### 4. Configuration
Update the `.env` file with your PostgreSQL credentials:
```env
DATABASE_URL=postgresql://<username>:<password>@localhost:5432/task_manager
SECRET_KEY=your_secret_key
```

### 5. Run the Application
```bash
python run.py
```
The application will be available at `http://127.0.0.1:5000`.

## API Documentation

### Tasks API
- `GET /api/tasks`: Retrieve all tasks for the logged-in user.
- `POST /api/tasks`: Add a new task.
- `PUT /api/tasks/<id>`: Update an existing task.
- `DELETE /api/tasks/<id>`: Delete a task.
- `GET /api/stats`: Get task analytics.

## Database Schema
- **users**: `id`, `username`, `password_hash`
- **tasks**: `id`, `user_id`, `title`, `description`, `priority`, `status`, `created_at`
