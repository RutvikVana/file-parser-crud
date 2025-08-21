# 📂 File Parser CRUD API

This is a simple backend project built with **FastAPI**.  
It lets you upload CSV files, track their upload/processing progress, parse the content into structured data, and manage files with basic CRUD operations.

---

## ✨ What it can do
- ✅ Upload files (CSV supported)
- ✅ Parse and store file content
- ✅ Track progress (uploading → processing → ready)
- ✅ Get parsed data once the file is ready
- ✅ List all uploaded files
- ✅ Delete files you don’t need

You can also explore all the APIs with Swagger UI at:  
👉 **http://127.0.0.1:8000/docs**

---

## 🛠️ Tech Used
- **FastAPI** – framework for building the API  
- **Uvicorn** – ASGI server to run the app  
- **SQLAlchemy** – database ORM  
- **SQLite** – database (lightweight, stored locally)  
- **Pandas** – for parsing CSV files  

---

## 🚀 How to Run Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/RutvikVana/file-parser-crud.git
   cd file-parser-crud
2. Create and activate a virtual environment:

python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate


3. Install dependencies:

pip install -r requirements.txt

4. Start the FastAPI server:

uvicorn app.main:app --reload


5. Open your browser and visit:
👉 http://127.0.0.1:8000/docs

🌍 Deployment

This project is ready to be deployed on Render.
A Procfile is already included with the correct start command.

📜 License

This project is under the MIT License – feel free to use and modify.
