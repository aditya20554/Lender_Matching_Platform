import { useParams, useNavigate } from "react-router-dom";
import api from "../api";

export default function Underwriting() {
  const { applicationId } = useParams();
  const navigate = useNavigate();

  const submit = async () => {
    const res = await api.post(`/underwriting/${applicationId}`);
    navigate(`/results/${applicationId}`, { state: res.data });
  };

  return (
    <div>
      <h2>Run Underwriting</h2>
      <p>Application ID: {applicationId}</p>
      <button onClick={submit}>Run Underwriting</button>
    </div>
  );
}
