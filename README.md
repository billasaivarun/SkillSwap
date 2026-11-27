# SkillSwap – Peer-to-Peer Skill Exchange Platform

SkillSwap is a full-stack web application that enables users to exchange skills through peer-to-peer learning. Users can share their expertise, discover learning opportunities, connect with other learners, manage skill exchange requests, and conduct online learning sessions through video meetings.

The platform aims to create a collaborative learning environment where users can teach what they know and learn something new from others.

## Features

- **User Authentication:** User registration, login, logout, and password validation.
- **Profile Management:** Create and update user profiles with personal information, location, bio, and learning interests.
- **Skill Management:** Add, view, edit, and delete skills offered by users.
- **Skill Discovery:** Explore available skills and discover potential learning partners.
- **Skill Matching:** Send, receive, accept, and reject skill exchange requests.
- **Direct Messaging:** Communicate with other users through a messaging system.
- **Notifications:** Receive notifications about messages and skill exchange activities, with read/unread tracking.
- **Session Scheduling:** Schedule skill exchange sessions with date, time, and duration details.
- **Video Conferencing:** Jitsi Meet integration enables users to join online learning sessions through meeting links.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| SQLite | Database management |
| HTML5 | Web page structure |
| CSS3 | Styling and layouts |
| JavaScript | Frontend interactions |
| Bootstrap | Responsive UI components |
| Jitsi Meet | Video conferencing integration |

## Application Workflow

1. Users register and create their accounts.
2. Users create profiles and specify the skills they can teach and want to learn.
3. Users explore available skills and discover other learners.
4. Users send skill exchange requests to potential learning partners.
5. Recipients can accept or reject exchange requests.
6. Users communicate through the direct messaging system.
7. Users schedule skill exchange sessions.
8. Accepted exchanges provide access to Jitsi Meet video sessions.

## Database

SkillSwap uses SQLite with Django ORM for database operations.

The application includes models for:

- User Profiles
- Skills
- Skill Categories
- Wanted Skills
- Skill Matches
- Exchange Requests
- Messages
- Notifications
- Sessions
- Reviews

## Installation and Setup

Follow these steps to run SkillSwap locally.

### 1. Clone the Repository

```bash
git clone https://github.com/billasaivarun/SkillSwap.git
```

### 2. Navigate to the Project Directory

```bash
cd SkillSwap
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```powershell
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project's root directory and add:

```env
DJANGO_SECRET_KEY=your-django-secret-key
```

Replace the placeholder with your own Django secret key.

**Note:** Keep your `.env` file private. It is excluded from Git through `.gitignore`.

### 7. Apply Database Migrations

```bash
python manage.py migrate
```

### 8. Start the Development Server

```bash
python manage.py runserver
```

### 9. Open the Application

Visit:

```text
http://127.0.0.1:8000/
```

## Testing

The project includes Django automated tests for skill validation, including:

- Minimum skill name length validation.
- Empty and whitespace-only skill rejection.
- Duplicate skill prevention.
- Case-insensitive duplicate validation.
- Valid skill submission.
- Preservation of existing profile data.

Run the automated tests using:

```bash
python manage.py test
```

## Project Structure

```text
SkillSwap/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── core/
│   ├── migrations/
│   ├── static/
│   │   └── core/
│   ├── templates/
│   │   └── core/
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Future Improvements

- Complete individual public user profile functionality.
- Implement a complete review and rating workflow.
- Add dedicated session history and management.
- Expand automated test coverage.
- Improve responsive design across devices.

## Author

**Varun**

GitHub: [@billasaivarun](https://github.com/billasaivarun)

**Project Repository:** [SkillSwap](https://github.com/billasaivarun/SkillSwap)