# Auth Server (FastAPI + SQLAlchemy + Docker)

A production-grade Authentication microservice using JWT access tokens and hashed refresh tokens.

## Features
- **JWT Authentication**: Short-lived (15m) access tokens.
- **Secure Refresh**: Long-lived (14d) opaque refresh tokens, stored as SHA256 hashes in DB.
- **Security**: Argon2 password hashing.
- **Roles**: Admin middleware checks.
- **Async**: Fully async stack (FastAPI, AsyncPG, SQLAlchemy 2.0).

## macOS Setup (Local)

**Prerequisites**: Python 3.11+, Docker Desktop.

1. **Install Dependencies**
   ```bash
   brew install poetry
   poetry install