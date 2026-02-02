import { useEffect, useState } from "react";
import { getLenders } from "../api";

export default function LenderList({ refresh }) {
  const [lenders, setLenders] = useState([]);

  useEffect(() => {
    loadLenders();
  }, [refresh]);

  const loadLenders = async () => {
    const res = await api.get("/lenders/");
    setLenders(res.data);
  };

  return (
    <div className="border p-4 rounded">
      <h2 className="text-xl mb-2">Lenders</h2>

      {lenders.length === 0 && (
        <p className="text-gray-500">No lenders available</p>
      )}

      <ul>
        {lenders.map((l) => (
          <li key={l.id}>
            {l.id} — {l.name}
          </li>
        ))}
      </ul>
    </div>
  );
}
