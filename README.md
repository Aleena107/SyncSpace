 
# SyncSpace – Real-Time Chat Application
SyncSpace is a web-based chat application built using Django and Socket.IO. It is designed to provide users with a simple platform to register, log in, join chat rooms, and communicate with other users.

## Features
- **User Registration:** Create an account using a username, email address, and password.
- **User Authentication:** Secure login and logout functionality.
- **Protected Pages:** Only authenticated users can access chat rooms.
- **Chat Rooms:** Join chat rooms using a room name.
- **Real-Time Messaging:** Send and receive messages using Socket.IO.
- **Message Storage:** Store chat messages in the database.
- **System Messages:** Display notifications when users join or leave a room.
- **Responsive UI:** Login and registration pages designed for desktop and mobile screens.

> Note: Real-time messaging is currently under development and requires the Socket.IO ASGI server setup to work correctly.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| Django Authentication | User registration and authentication |
| Socket.IO | Real-time communication |
| HTML5 | Page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactions |
| SQLite | Database |

## Project Structure
```text
SyncSpace/
│
├── venv/
│
├── syncspace/
│   ├── manage.py
│   │
│   ├── syncspace/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── ...
│   │
│   └── chat/
│       ├── migrations/
│       ├── templates/
│       │   ├── base.html
│       │   ├── login.html
│       │   ├── register.html
│       │   ├── room_entry.html
│       │   └── chat.html
│       │
│       ├── models.py
│       ├── views.py
│       ├── forms.py
│       ├── socketio_events.py
│       └── ...
│
└── .gitignore
```

## Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/Aleena107/SyncSpace.git
```

### 2. Navigate to the Project Directory
```bash
cd SyncSpace
cd syncspace
```

### 3. Create and Activate a Virtual Environment
```bash
python -m venv venv
```

On Windows:

```bash
venv\Scripts\activate
```

If your virtual environment is already located in the outer `SyncSpace` folder, activate it using:

```bash
..\venv\Scripts\activate
```

### 4. Install Dependencies
```bash
pip install django python-socketio uvicorn asgiref Pillow
```

### 5. Apply Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Start the Development Server
Run the application using Uvicorn to support the ASGI application and Socket.IO:

```bash
python -m uvicorn syncspace.asgi:application --host 127.0.0.1 --port 8000
```

### 7. Open the Application
Visit:

```text
http://127.0.0.1:8000/
```

## Application Workflow
1. Register a new account.
2. Log in using your credentials.
3. Enter a chat room name.
4. Join the selected room.
5. Send and receive messages.
6. Log out when finished.

## Future Enhancements
- User profiles and profile pictures.
- Private one-to-one conversations.
- Group creation and member management.
- Online and offline user status.
- Typing indicators.
- Message notifications.
- Unread message counts.

## Author

**Aleena Biju**
- GitHub: [Aleena107](https://github.com/Aleena107)
- Portfolio: [aleena107.github.io/Portfolio](https://aleena107.github.io/Portfolio)

---

*SyncSpace is an ongoing project. More features and improvements will be added as development progresses.*
