# ANSentinel

**ANSentinel** is a robust, real-time server monitoring solution designed to provide instant visibility into your infrastructure's health. By leveraging modern web technologies, it offers a sleek, responsive dashboard for tracking critical system metrics like CPU usage, memory consumption, and disk space across multiple servers.

Built with performance and scalability in mind, ANSentinel uses a decoupled architecture: a lightweight Python agent collects data, a Django backend processes and broadcasts it via WebSockets, and a Next.js frontend visualizes it dynamically.

---

## 🚀 Key Features

*   **Real-Time Monitoring**: Instant updates for CPU, Memory, and Disk usage using WebSockets (Django Channels).
*   **Multi-Server Support**: Monitor multiple servers simultaneously from a single dashboard.
*   **Interactive Dashboard**: A modern, responsive UI built with **Next.js** and **Tailwind CSS**.
*   **Dynamic Visualizations**: Beautiful, animated charts powered by **Chart.js** to track performance trends over time.
*   **Lightweight Agent**: A simple Python script that runs on any target machine with minimal overhead.
*   **Alert System**: (In Progress) Backend logic to detect and flag high resource usage anomalies.

---

## 🛠️ Tech Stack

### Backend
*   **Framework**: [Django](https://www.djangoproject.com/) & [Django REST Framework](https://www.django-rest-framework.org/)
*   **Real-time Communication**: [Django Channels](https://channels.readthedocs.io/) (Daphne)
*   **Database**: MySQL (Production) / SQLite (Dev)
*   **Caching/Message Broker**: [Redis](https://redis.io/)

### Frontend
*   **Framework**: [Next.js](https://nextjs.org/) (App Router)
*   **Library**: [React](https://react.dev/)
*   **Styling**: [Tailwind CSS](https://tailwindcss.com/)
*   **Charts**: [Chart.js](https://www.chartjs.org/) & [react-chartjs-2](https://react-chartjs-2.js.org/)

### Agent
*   **Language**: Python
*   **Libraries**: `psutil` (System metrics), `requests` (API communication)

---

## 📋 Prerequisites

Before you begin, ensure you have the following installed on your machine:

*   **Python 3.10+**
*   **Node.js 18+** & **npm**
*   **Redis Server** (Required for WebSocket functionality)
*   **MySQL Server** (Optional for dev, recommended for prod)

---

## ⚡ Getting Started

Follow these steps to set up the project locally.

### 1. Backend Setup (Django)

The backend handles API requests and WebSocket connections.

1.  **Navigate to the backend directory:**
    ```bash
    cd backend
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    # Linux/MacOS
    source venv/bin/activate
    # Windows
    .\venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment Variables:**
    Create a `.env` file in the `backend/backend` directory (next to `settings.py`) and add your database configurations.
    ```env
    DEBUG=True
    SECRET_KEY=your-secret-key
    DATABASE_NAME=ansentinel
    DATABASE_USER=root
    DATABASE_PASSWORD=password
    DATABASE_HOST=localhost
    DATABASE_PORT=3306
    REDIS_HOST=127.0.0.1
    REDIS_PORT=6379
    ```

5.  **Run Migrations:**
    ```bash
    python manage.py migrate
    ```

6.  **Start the Development Server:**
    ```bash
    python manage.py runserver
    ```
    The backend API will be available at `http://127.0.0.1:8000`.

### 2. Frontend Setup (Next.js)

The frontend displays the monitoring dashboard.

1.  **Navigate to the frontend directory:**
    ```bash
    cd frontend
    ```

2.  **Install dependencies:**
    ```bash
    npm install
    ```

3.  **Start the Development Server:**
    ```bash
    npm run dev
    ```
    Open `http://localhost:3000` in your browser to view the dashboard.

### 3. Agent Setup

The agent runs on the server you want to monitor.

1.  **Navigate to the agent directory:**
    ```bash
    cd agent
    ```

2.  **Install Agent Dependencies:**
    It's recommended to use a separate virtual environment for the agent if deploying on a different machine.
    ```bash
    pip install psutil requests
    ```

3.  **Configure the Agent:**
    Open `agent.py` and update the `API_URL` and `SERVER_TOKEN` if necessary.
    *   `API_URL`: Points to your backend API (e.g., `http://YOUR_BACKEND_IP:8000/api/metrics/`)
    *   `SERVER_TOKEN`: Must match a valid token created in your backend (or use the default for testing).

4.  **Run the Agent:**
    ```bash
    python agent.py
    ```
    You should see logs indicating data is being sent successfully.

---

## 📂 Project Structure

```
ansentinel/
├── backend/            # Django Backend source code
│   ├── backend/        # Project settings and configuration
│   ├── monitoring/     # App for metrics, servers, and alerts
│   ├── manage.py       # Django management script
│   └── requirements.txt
├── frontend/           # Next.js Frontend source code
│   ├── app/            # App Router pages and layouts
│   ├── public/         # Static assets
│   └── package.json    # Frontend dependencies
└── agent/              # Python monitoring agent
    └── agent.py        # Script to collect and send metrics
```

---

## 🤝 Contributing

Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
