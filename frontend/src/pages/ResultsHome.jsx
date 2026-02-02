import { useState } from "react";
import { useNavigate } from "react-router-dom";

export default function ResultsHome() {
  const [applicationId, setApplicationId] = useState("");
  const navigate = useNavigate();

  const viewResults = () => {
    if (!applicationId) return;
    navigate(`/results/${applicationId}`);
  };

  return (
    <div>
      <h2>View Match Results</h2>

      <input
        placeholder="Enter Application ID"
        value={applicationId}
        onChange={(e) => setApplicationId(e.target.value)}
      />

      <button onClick={viewResults} style={{ marginLeft: 8 }}>
        View Results
      </button>
    </div>
  );
}
