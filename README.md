# ANSentinel

ANSentinel is a real-time server monitoring dashboard that visualizes critical system metrics (CPU, Memory, Disk) using WebSockets. It consists of a Django backend, a Next.js frontend, and a lightweight Python agent.

## Features
- **Real-time Monitoring**: Live updates of CPU, Memory, and Disk usage via WebSockets.
- **Interactive Dashboard**: Modern UI built with Next.js 14+ (App Router) and Tailwind CSS.
- **Dynamic Charts**: Visualizes performance trends using Chart.js.
- **Agent-based**: Decoupled Python agent that can run on any server to report metrics.
- **Alert System**: Backend logic to flag high resource usage.

## Tech Stack
- **Backend**: Django, Django REST Framework, Django Channels (Daphne), Redis, MySQL.
- **Frontend**: Next.js, React, Tailwind CSS, Chart.js.
- **Agent**: Python (psutil).

## Prerequisites
- **Python 3.10+**
- **Node.js 18+**
- **Redis Server** (Required for WebSocket channel layers)
- **MySQL Database** (Configured in settings)
 
## Setup Instructions

### 1. Backend Setup (Django)

1.  Navigate to the backend directory:
    ```bash
    cd backend
    ```

2.  Create and activate a virtual environment:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

4.  Configure Environment Variables:
    -   Ensure `.env` exists with database credentials (`DATABASE_NAME`, `DATABASE_USER`, `DATABASE_PASSWORD`, etc.).

5.  Run Migrations and Start Server:
    ```bash
    python manage.py migrate
    python manage.py runserver
    ```
    The backend runs at `http://127.0.0.1:8000`.

### 2. Frontend Setup (Next.js)

1.  Navigate to the frontend directory:
    ```bash
    cd frontend
    ```

2.  Install dependencies:
    ```bash
    npm install
    # Ensure chart.js is installed
    npm install chart.js react-chartjs-2
    ```

3.  Run the development server:
    ```bash
    npm run dev
    ```
    The dashboard runs at `http://localhost:3000`.

### 3. Agent Setup

The agent runs on the target machine you want to monitor.

1.  Navigate to the agent directory:
    ```bash
    cd agent
    ```

2.  Install required libraries:
    ```bash
    pip install psutil requests
    ```

3.  Run the agent:
    ```bash
    python3 agent.py
    ```

## Usage
1.  Ensure Redis is running (`redis-server`).
2.  Start the Backend.
3.  Start the Frontend.
4.  Run the Agent to start sending data.
5.  Open `http://localhost:3000/dashboard` to view live metrics.

## API Endpoints

### Report Metrics
-   **URL**: `/api/metrics/`
-   **Method**: `POST`
-   **Payload**:
    ```json
    {
      "token": "YOUR_SERVER_TOKEN",
      "cpu": 45.5,
      "memory": 60.2,
      "disk": 30.1
    }
    ```

### WebSocket
-   **URL**: `ws://127.0.0.1:8000/ws/metrics/`
-   **Events**: Receives updates when new metrics are posted.
