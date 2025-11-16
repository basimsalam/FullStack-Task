import React from "react";
import Modal from "react-modal";

Modal.setAppElement("#root");

const TrainingModal = ({ isOpen, onClose, trainings }) => {
  return (
    <Modal
      isOpen={isOpen}
      onRequestClose={onClose}
      className="bg-white p-6 rounded-lg shadow-lg max-w-md mx-auto mt-20"
      overlayClassName="fixed inset-0 bg-black bg-opacity-50"
    >
      <h2 className="text-xl font-bold mb-4">Trainings</h2>
      <ul className="space-y-2">
        {trainings && trainings.length > 0 ? (
          trainings.map((t) => (
            <li key={t.training_id || t.id} className="p-2 border rounded">
              {t.title}{" "}
              {t.assigned_date ? `- Assigned on: ${new Date(t.assigned_date).toLocaleDateString()}` : ""}
            </li>
          ))
        ) : (
          <li>No trainings available</li>
        )}
      </ul>
      <button
        onClick={onClose}
        className="mt-4 px-4 py-2 bg-blue-500 text-white rounded"
      >
        Close
      </button>
    </Modal>
  );
};

export default TrainingModal;
