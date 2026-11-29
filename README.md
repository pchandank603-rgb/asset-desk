# Asset Desk

## Overview

Asset Desk is a full-stack hardware asset management application built using FastAPI, React, SQLite, and Docker.

## Features

- Device Inventory Management
- Search Devices
- Country Filtering
- Pagination
- Dashboard Analytics
- Device Detail View
- Device Update Functionality
- AI Data Quality Detection
- AI Suggestions
- Automated Testing

## Technology Stack

### Backend

- FastAPI
- SQLite
- SQLAlchemy
- Pytest

### Frontend

- React
- Axios
- Recharts

### Containerization

- Docker
- Docker Compose

## APIs

### Device APIs

- GET /devices
- GET /devices/{id}
- PUT /devices/{id}

### Dashboard APIs

- GET /dashboard
- GET /count

### AI APIs

- GET /ai/issues
- GET /ai/suggestions

## Running Backend

```bash
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

## Running Frontend

```bash
npm install
npm run dev
```

## Running Tests

```bash
pytest
```

## Docker

```bash
docker compose up
```

## AI Data Quality Detection

The system detects:

- Missing Serial Numbers
- Duplicate Serial Numbers
- Negative Cost Values

The AI module generates suggestions that can be reviewed and approved by users.

## Future Improvements

- Real LLM Integration
- Authentication and Authorization
- Advanced Analytics
- Better Dashboard Visualizations
- Automatic Data Normalization

## Test Results

- 5 Automated Tests Passing

## Author

P Chandan Kumar