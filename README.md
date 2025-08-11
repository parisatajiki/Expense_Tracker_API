# Expense Tracker API  

A backend API built with **Django REST Framework** and **JWT authentication** for managing personal expenses.  
Each user can sign up, log in, and manage their own expenses securely, with filtering options for category.

https://roadmap.sh/projects/expense-tracker-api

---

##  Features  
- **User Authentication**  
  - Sign up as a new user  
  - Log in with JWT authentication  
- **Expense Management**  
  - Create, Read, Update, Delete expenses  
  - Each expense has title, category, and date  
- **Categories**  
  - Groceries, Leisure, Electronics, Utilities, Clothing, Health, Others  
- **Filtering**  
  - category  
- **Data Privacy**  
  - Each user can only access their own expenses  

---


## 📦 Installation  

1. **Clone the repository**  
```bash
git clone https://github.com/your-username/expense-tracker-api.git
cd expense-tracker-api
```

2. **Run migrations**  
```bash
python manage.py migrate
```

3. **Start the development server**  
```bash
python manage.py runserver
```


##  API Endpoints  

| Method | Endpoint              | Description |
|--------|-----------------------|-------------|
| POST   | `/add`                 | Create a new expense |
| GET    | `/list`                | List all expenses for the authenticated user |
| DELETE | `/delete/<id>`         | Delete an expense by ID |
| PUT    | `/update/<id>`         | Update an expense by ID |
| GET    | `/filter`              | Filter expenses by category |
---

