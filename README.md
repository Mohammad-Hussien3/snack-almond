# 🥜 Snack Almond Backend

A modern, high-performance backend for a food ordering platform, built with **Django 5** and **Django Channels**. This system features a robust REST API for menu management and utilizes WebSockets for real-time order status tracking. The entire application is containerized with Docker for easy deployment.

## 🚀 Key Features

### 🍔 Menu Management (`meal` app)
* **Category & Item Management:** Full CRUD capabilities for managing food categories and menu items.
* **Detailed Models:** Support for item descriptions, pricing, images, and category associations.

### 🛍️ Order System (`orders` app)
* **Order Processing:** endpoints to create, view, and manage customer orders.
* **Order Lifecycle:** Tracks orders through various states (e.g., Pending, In Progress, Delivered).

### ⚡ Real-Time Capabilities
* **Live Updates:** Uses **Django Channels** and **WebSockets** to push instant order status updates to the client without page refreshes.
* **Redis Integration:** Utilizes Redis as the channel layer backbone for handling asynchronous messages.

### 🐳 Infrastructure
* **Dockerized:** Fully containerized setup using `docker-compose`.
* **Production Server:** Uses **Daphne** (ASGI) for handling WebSockets and **Nginx** as a reverse proxy/static file server.

## 🛠️ Tech Stack

* **Framework:** Python / Django 5
* **API:** Django REST Framework
* **Real-time:** Django Channels & Redis
* **Authentication:** JWT (JSON Web Token) via `rest_framework_simplejwt`
* **Deployment:** Docker, Docker Compose, Nginx

## 📦 Installation & Setup

1.  **Clone the Repository**
    ```bash
    git clone <repository-url>
    cd snack-almond
    ```

2.  **Environment Configuration**
    Create a `.env` file in the root directory (same level as `manage.py`) to configure your secrets and database connections.
    ```env
    SECRET_KEY=your_secret_key_here
    DEBUG=True
    ALLOWED_HOSTS=localhost,127.0.0.1
    REDIS_HOST=redis
    REDIS_PORT=6379
    ```

3.  **Run with Docker Compose**
    Build and start the containers. This will start Django (Daphne), Redis, and Nginx.
    ```bash
    docker-compose up -d --build
    ```

4.  **Access the Application**
    * **API Root:** `http://snackalmond.duckdns.org/`
    * **Admin Panel:** `http://snackalmond.duckdns.org//admin/`

## 📂 Project Structure

* `res/`: Main project settings and ASGI configuration.
* `meal/`: Application logic for menu items and categories.
* `orders/`: Application logic for order management and WebSocket consumers.
* `nginx/`: Configuration for the Nginx reverse proxy.
* `Dockerfile` & `docker-compose.yml`: Containerization logic.