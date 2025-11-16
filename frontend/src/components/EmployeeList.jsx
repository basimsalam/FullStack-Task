import React, { useEffect, useState } from "react";
import {
  getEmployees,
  getEmployeeTrainings,
  getEmployeeSkills,
  recommendTraining as apiRecommendTraining,
} from "../api";
import EmployeeModal from "./EmployeeModal";

const EmployeeList = () => {
  const [employees, setEmployees] = useState([]);
  const [modalOpen, setModalOpen] = useState(false);
  const [modalItems, setModalItems] = useState([]);
  const [modalTitle, setModalTitle] = useState("");
  const [modalType, setModalType] = useState("trainings"); 

  useEffect(() => {
    fetchEmployees();
  }, []);

  const fetchEmployees = async () => {
    try {
      const res = await getEmployees();
      setEmployees(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  const viewTrainings = async (id) => {
    try {
      const res = await getEmployeeTrainings(id);
      setModalItems(res.data);
      setModalTitle("Employee Trainings");
      setModalType("trainings");
      setModalOpen(true);
    } catch (err) {
      console.error(err);
    }
  };

  const viewSkills = async (id) => {
    try {
      const res = await getEmployeeSkills(id);
      setModalItems(res.data);
      setModalTitle("Employee Skills");
      setModalType("skills");
      setModalOpen(true);
    } catch (err) {
      console.error(err);
    }
  };

  const recommendTraining = async (id) => {
    try {
      const res = await apiRecommendTraining(id);
      setModalItems(res.data);
      setModalTitle("Recommended Trainings");
      setModalType("trainings");
      setModalOpen(true);
    } catch (err) {
      console.error(err);
      alert("No recommended trainings available");
    }
  };

  return (
    <div className="p-6">
      <h1 className="text-2xl font-bold mb-4">Employees</h1>
      <table className="min-w-full bg-white border">
        <thead>
          <tr>
            <th className="py-2 border">Name</th>
            <th className="py-2 border">Email</th>
            <th className="py-2 border">Department</th>
            <th className="py-2 border">Actions</th>
          </tr>
        </thead>
        <tbody>
          {employees.map((emp) => (
            <tr key={emp.id}>
              <td className="border px-2">{emp.name}</td>
              <td className="border px-2">{emp.email}</td>
              <td className="border px-2">{emp.department}</td>
              <td className="border px-2 space-x-2">
                <button
                  onClick={() => viewTrainings(emp.id)}
                  className="px-2 py-1 bg-green-500 text-white rounded"
                >
                  View Trainings
                </button>
                <button
                  onClick={() => viewSkills(emp.id)}
                  className="px-2 py-1 bg-yellow-500 text-white rounded"
                >
                  View Skills
                </button>
                <button
                  onClick={() => recommendTraining(emp.id)}
                  className="px-2 py-1 bg-blue-500 text-white rounded"
                >
                  Recommend Training
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>

      <EmployeeModal
        isOpen={modalOpen}
        onClose={() => setModalOpen(false)}
        items={modalItems}
        title={modalTitle}
        type={modalType}
      />
    </div>
  );
};

export default EmployeeList;
