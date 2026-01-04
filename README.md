🛡️ Production-Grade Auth Server (FastAPI + PostgreSQL)
This project is a production-ready Authentication microservice designed for modern web applications. It implements best practices for security, database management, and architecture.

Features:

🔐 JWT Authentication: Secure Access Token (15 min) and Refresh Token (14 days) implementation.

🔄 Refresh Token Rotation: Security mechanism to detect token theft (Revoke capability).

🛡️ Security: Industry-standard password hashing using Argon2.

👤 Role Management: Admin and User authorization infrastructure with middleware checks.

🐳 Docker: Ready-to-deploy containerization setup.

⚡ Tech Stack: Python 3.11+, FastAPI, SQLAlchemy 2.0 (Async), PostgreSQL, Alembic.

🚀 Installation & Setup
You only need Docker and Git installed on your machine to run this project.

Step 1: Clone the Repository

Bash
git clone https://github.com/ilkernedim/auth-server.git
cd auth-server
Step 2: Configure Environment Variables

Create the actual environment file by copying the example. The default settings are pre-configured for Docker.

Bash
cp .env.example .env
Step 3: Run with Docker (Recommended)

This command sets up the database, applies migrations, and starts the server automatically.

Bash
docker-compose up -d --build
(Note: It may take 10-15 seconds for the database to be ready on the first run.)

🛠️ How to Test? (Swagger UI)
Once the server is running, open your browser and go to:

👉 http://localhost:8000/docs

Testing Scenario:

Register: Use the POST /auth/register endpoint to create a new user.

Login: Use POST /auth/login with your credentials. Copy the access_token from the response.

Authorize: Click the Authorize button at the top right. (In FastAPI Swagger, you can simply re-enter your username/password to authorize automatically).

View Profile: Execute the GET /auth/me endpoint. If authorized, you will see your user profile data.

💻 Local Development
If you prefer to run the project locally without Docker (Python environment):

Prerequisites: Python 3.11+ and a running PostgreSQL instance.

Setup Virtual Environment:

Bash
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
Install Dependencies:

Bash
pip install -r requirements.txt
# Or if using poetry: poetry install
Start Database (via Docker):

Bash
docker-compose up -d db
Run Migrations:

Bash
# Ensure POSTGRES_SERVER=localhost in your .env file
alembic upgrade head
Start Server:

Bash
uvicorn app.main:app --reload
📂 Project Structure
Plaintext
auth-server/
├── app/
│   ├── core/       # Security configs, JWT handlers, Settings
│   ├── db/         # Database connection and session management
│   ├── models/     # SQLAlchemy database models
│   ├── schemas/    # Pydantic schemas for data validation
│   ├── services/   # Business logic layer
│   ├── api/        # API Routes and Dependencies
│   └── main.py     # Application entry point
├── alembic/        # Database migrations
├── tests/          # Pytest suite
└── docker-compose.yml
📝 License
This project is licensed under the MIT License.