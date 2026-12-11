
import os

# Project root directory
root = "."

# Define folders
directories = [
    "backend/app",
    "backend/data",
    "backend/models",
    "backend/training",
    "frontend/src"
]

# Define files
files = [
    "backend/app/__init__.py",
    "backend/app/main.py",
    "backend/app/schemas.py",
    "backend/data/delivery_data.csv",
    "backend/training/train_model.py",
    "backend/models/time_model.py",
    "backend/models/cost_model.py",
    "backend/models/delay_model.py",
    "backend/models/cluster_model.py",
    "backend/requirements.txt",
    "frontend/src/App.jsx",
    "frontend/src/App.css",
    "frontend/src/api.js",
    "frontend/src/main.jsx",
    "frontend/index.html",
    "frontend/package.json"
]

# Create directories
for directory in directories:
    path = os.path.join(root, directory)
    os.makedirs(path, exist_ok=True)

# Create empty files
for file in files:
    path = os.path.join(root, file)

    with open(path, "w") as f:
        pass

print("SkyDawn AI Fullstack project created successfully!")
