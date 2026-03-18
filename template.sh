#!/bin/bash

# Root files
touch main.py
touch .env
touch .env.example
touch requirements.txt
touch README.md
touch .gitignore

# app folder
mkdir -p app/api/routes
mkdir -p app/core
mkdir -p app/models
mkdir -p app/schemas
mkdir -p app/services

# app __init__ files
touch app/__init__.py
touch app/api/__init__.py
touch app/api/routes/__init__.py
touch app/core/__init__.py
touch app/models/__init__.py
touch app/schemas/__init__.py
touch app/services/__init__.py

# app files
touch app/api/routes/chat.py
touch app/api/routes/health.py
touch app/core/config.py
touch app/core/database.py
touch app/models/db_models.py
touch app/schemas/chat_schema.py
touch app/services/rag_service.py
touch app/services/vector_store.py

# scripts folder
mkdir -p scripts
touch scripts/__init__.py
touch scripts/build_index.py

echo "✅ Project structure ready!"