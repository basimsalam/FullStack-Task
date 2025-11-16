import axios from "axios";

const API = axios.create({
  baseURL: "http://localhost:8000",
});

// Export functions
export const getEmployees = () => API.get("/employee");
export const getEmployeeTrainings = (id) => API.get(`/employee/${id}/trainings`);
export const recommendTraining = (id) => API.post(`/recommend-training`, { employee_id: id });

export const getEmployeeSkills = (employeeId) => {
  return axios.get(`http://localhost:8000/employee/${employeeId}/skills`);
};
