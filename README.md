# rockyyy

## Simple REST API - Problem Solver

A simple REST API built with Python Flask for managing problems and solutions.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the API:
```bash
python app.py
```

The API will start on `http://localhost:5000`

## API Endpoints

### Health Check
- **GET** `/api/health` - Check if API is running

### Problems
- **GET** `/api/problems` - Get all problems
- **GET** `/api/problems/<id>` - Get a specific problem
- **POST** `/api/problems` - Create a new problem
- **PUT** `/api/problems/<id>` - Update a problem
- **DELETE** `/api/problems/<id>` - Delete a problem

## Example Usage

### Create a problem:
```bash
curl -X POST http://localhost:5000/api/problems \
  -H "Content-Type: application/json" \
  -d '{"title": "Fix login bug", "description": "Users cannot login", "status": "pending"}'
```

### Get all problems:
```bash
curl http://localhost:5000/api/problems
```

### Update a problem:
```bash
curl -X PUT http://localhost:5000/api/problems/1 \
  -H "Content-Type: application/json" \
  -d '{"status": "solved", "solution": "Fixed authentication token"}'
```

### Delete a problem:
```bash
curl -X DELETE http://localhost:5000/api/problems/1
```