import React from "react";

const EmployeeModal = ({ isOpen, onClose, items, title, type }) => {
  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex justify-center items-center z-50">
      <div className="bg-white p-6 rounded w-1/2 max-h-[80vh] overflow-auto">
        <h2 className="text-xl font-bold mb-4">{title}</h2>

        {items.length === 0 ? (
          <p>No records found</p>
        ) : (
          <ul>
            {items.map((item) => (
              <li key={item.id} className="mb-2">
                {type === "skills" ? (
                  <>
                    {item.skill_name} - {item.proficiency_level}
                  </>
                ) : (
                  <>
                    {item.title}
                  </>
                )}
              </li>
            ))}
          </ul>
        )}

        <button
          onClick={onClose}
          className="mt-4 px-4 py-2 bg-red-500 text-white rounded"
        >
          Close
        </button>
      </div>
    </div>
  );
};

export default EmployeeModal;
