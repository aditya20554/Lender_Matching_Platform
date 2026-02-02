import { useState } from "react";
import { getApplication } from "../api";

export default function ApplicationDetail() {
  const [id, setId] = useState("");
  const [data, setData] = useState(null);
  const [msg, setMsg] = useState("");

  const load = async () => {
    setMsg("");
    setData(null);

    if (!id) {
      setMsg("Enter a loan_request_id");
      return;
    }

    try {
      const res = await getApplication(Number(id));
      setData(res.data);
    } catch (err) {
      console.error(err.response?.data || err);
      setMsg("Application not found ❌");
    }
  };

  return (
    <div>
      <h2>Application Detail</h2>

      <div style={{ display: "flex", gap: 10, alignItems: "center" }}>
        <input
          placeholder="loan_request_id"
          value={id}
          onChange={(e) => setId(e.target.value)}
        />
        <button onClick={load}>Fetch</button>
      </div>

      {msg && <p>{msg}</p>}

      {data && (
        <pre style={{ background: "#f6f6f6", padding: 12 }}>
          {JSON.stringify(data, null, 2)}
        </pre>
      )}
    </div>
  );
}
