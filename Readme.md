# Training Management System

A simple **Training Management System** built with **FastAPI** (Python) for the backend and **React** for the frontend.  
This system allows managing employees, skills, trainings, and recommended trainings.

---

## Features

- Add employees along with their skills
- Create and assign trainings to employees
- View assigned trainings per employee
- Recommend trainings based on skills and previous trainings
- Prevent assigning the same training within 2 years
- React frontend with modal views for trainings

---

## Tech Stack

- **Backend:** FastAPI, SQLAlchemy, SQLite
- **Frontend:** React, Axios, TailwindCSS
- **Database:** SQLite

---

## Project Structure

- **backend**/
-  main.py
-  models.py
-  schemas.py
-  database.py

- **frontend**/
- src/
-  api.js
-  components/
-  EmployeeList.jsx
-  TrainingModal.jsx


---

## Backend Setup (FastAPI)

1. **Create a virtual environment and activate it**

```bash
python -m venv venv
source venv/bin/activate      # Linux / Mac
venv\Scripts\activate         # Windows

2. **Create a virtual environment and activate it**

pip install -r requirements.txt

3. **Run the app**

uvicorn main:app --reload



## Frontend Setup (FastAPI)

cd frontend

npm install react react-dom
npm install axios
npm install react-modal


npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p


npm start






