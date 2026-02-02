import { useEffect, useState } from "react";
import { getLenders } from "../api";

export default function LenderList({ refresh }) {
  const [lenders, setLenders] = useState([]);

  useEffect(() => {
    loadLenders();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [refresh]);

  const loadLenders = async () => {
    const res = await getLenders();
    setLenders(res.data || []);
  };

  return (
    <div>
      {lenders.length === 0 ? (
        <p>No lenders available</p>
      ) : (
        <ul>
          {lenders.map((l) => (
            <li key={l.id}>
              {l.id} — {l.name}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
