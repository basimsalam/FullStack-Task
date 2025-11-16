# Training Management System - API Routes

---

## Employee APIs

These endpoints handle operations related to employees.

- **`GET /employees`**  
  - Returns a list of all employees in the system.  
  - Example: Use this to show all employees on a dashboard.

- **`POST /employees`**  
  - Adds a new employee to the system.  
  - Send employee data in the request body (name, email, department, hire date).

- **`GET /employees/{id}`**  
  - Retrieves details of a specific employee by their `id`.  
  - Example: Show an employee’s profile or details page.

---

## Skill APIs

These manage the skills database.

- **`GET /skills`**  
  - Returns a list of all skills available in the system.  
  - Useful for showing skills in dropdowns or reports.

- **`POST /skills`**  
  - Adds a new skill to the system.  
  - Example: Track a new technology skill.

---

## Training APIs

These manage training programs.

- **`GET /trainings`**  
  - Returns all available trainings.  
  - Example: Display all trainings in the dashboard or catalog.

- **`POST /trainings`**  
  - Adds a new training program.  
  - Specify details like which skill it relates to and the duration.

---

## Training Assignment APIs

These deal with assigning trainings to employees.

- **`POST /assign-training`**  
  - Assigns a specific training to an employee.  
  - **Important:** Checks to ensure the same training is not assigned to the same employee within 2 years.

- **`GET /employee-trainings/{employee_id}`**  
  - Lists all trainings assigned (or completed) for a specific employee.  
  - Useful for employee dashboards or reporting.

---

## Dashboard APIs

These provide aggregated insights and reports.

- **`GET /dashboard/employee-training-status`**  
  - Shows the status of trainings for employees: completed, pending, or overdue.  
  - Useful for managers to track progress.

- **`GET /dashboard/skill-gap`**  
  - Lists which employees are missing key skills.  
  - Useful for HR or L&D teams to plan trainings.
