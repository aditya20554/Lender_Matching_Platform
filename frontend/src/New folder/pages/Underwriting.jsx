import { useParams, useNavigate } from "react-router-dom";
import { useState } from "react";
import api from "../api";

export default function Underwriting() {
  const { applicationId } = useParams();
  const navigate = useNavigate();
  const [data, setData] = useState({
    credit_score: "",
    years_in_business: "",
  });

  const submit = async () => {
    const res = await api.post(
      `/underwriting/underwrite/${applicationId}`,
      {
        credit_score: Number(data.credit_score),
        years_in_business: Number(data.years_in_business),
      }
    );

    navigate(`/results/${applicationId}`, { state: res.data });
  };

  return (
    <div>
      <h2>Underwriting</h2>
      <input
        placeholder="Credit Score"
        onChange={(e) =>
          setData({ ...data, credit_score: e.target.value })
        }
      />
      <input
        placeholder="Years in Business"
        onChange={(e) =>
          setData({ ...data, years_in_business: e.target.value })
        }
      />
      <button onClick={submit}>Run</button>
    </div>
  );
}
