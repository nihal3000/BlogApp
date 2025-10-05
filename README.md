# ✒️ Modern Blog App (FastAPI + Streamlit)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.103%2B-green?style=for-the-badge&logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-1.27%2B-red?style=for-the-badge&logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

A full-stack blog application built to demonstrate a modern, decoupled web architecture using Python. The backend is a robust API powered by FastAPI, and the frontend is a dynamic, interactive UI built with Streamlit.

---

### ✨ Live Demo

The application is deployed on Render as two separate services:

* **Live Frontend:** [**blog-frontend.onrender.com**](https://your-frontend-url.onrender.com)
* **API Docs:** [**blog-backend.onrender.com/docs**](https://your-backend-url.onrender.com/docs)

*(Note: Free Render instances may spin down and take 30-60 seconds to load on the first visit.)*

---

### 🚀 Features

* **Full CRUD Functionality:** Create, Read, Update, and Delete blog posts.
* **Persistent Storage:** Data is saved in a SQLite database, so your posts are safe even after a server restart.
* **Decoupled Architecture:** The Streamlit frontend is completely separate from the FastAPI backend, communicating only through the defined API.
* **Interactive UI:** A clean, user-friendly interface for managing blog content without writing any code.
* **Automatic API Documentation:** FastAPI provides interactive Swagger UI and ReDoc documentation out of the box.

---

### 🛠️ Tech Stack & Architecture

This project demonstrates a modern approach where the frontend and backend are independent services.

* **Backend:**
    * **FastAPI:** For the high-performance, asynchronous API.
    * **Pydantic:** For robust data validation and serialization.
    * **SQLAlchemy ORM:** To interact with the database.
    * **SQLite:** As the simple, file-based database.
    * **Uvicorn/Gunicorn:** As the ASGI server for development and production.

* **Frontend:**
    * **Streamlit:** To create the interactive web UI with pure Python.
    * **Requests:** To communicate with the FastAPI backend.

The Streamlit app makes HTTP requests to the FastAPI endpoints to fetch, create, update, or delete data. This separation of concerns makes the application scalable and maintainable.

---

### 🏁 Getting Started

Follow these instructions to get the project running on your local machine.

#### Prerequisites

* Python 3.10 or higher
* Git

#### Installation & Setup

1.  **Clone the repository:**
    ```sh
    git clone [https://github.com/your-username/modern_blog_app.git](https://github.com/your-username/modern_blog_app.git)
    cd modern_blog_app
    ```

2.  **Create and activate a virtual environment:**
    ```sh
    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate

    # For Windows
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install the required dependencies:**
    ```sh
    pip install -r requirements.txt
    ```

#### Running the Application

You need to run the backend and frontend in two separate terminal windows.

1.  **Start the Backend (FastAPI):**
    *In your first terminal, run:*
    ```sh
    uvicorn backend.main:app --reload
    ```
    The API will be available at `http://127.0.0.1:8000`. You can access the interactive API docs at `http://127.0.0.1:8000/docs`.

2.  **Start the Frontend (Streamlit):**
    *In your second terminal, run:*
    ```sh
    streamlit run frontend/app.py
    ```
    The Streamlit application will open in your browser at `http://localhost:8501`.

---

### 📖 API Endpoints

The backend exposes the following REST API endpoints:

| Method   | Endpoint           | Description                      |
| :------- | :----------------- | :------------------------------- |
| `POST`   | `/posts/`          | Create a new post.               |
| `GET`    | `/posts/`          | Retrieve a list of all posts.    |
| `GET`    | `/posts/{post_id}` | Retrieve a single post by its ID.|
| `PUT`    | `/posts/{post_id}` | Update an existing post.         |
| `DELETE` | `/posts/{post_id}` | Delete a post.                   |

---


*Crafted with ❤️ on a Sunday afternoon.*
