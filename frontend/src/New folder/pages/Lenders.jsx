import { useEffect, useState } from "react";
import api from "../api";

export default function Lenders() {
  const [lenders, setLenders] = useState([]);

  useEffect(() => {
    api.get("/lenders/").then((res) => setLenders(res.data || []));
  }, []);

  return (
    <div>
      <h2>Lenders</h2>
      {lenders.length === 0 && <p>No lenders found</p>}
      <ul>
        {lenders.map((l) => (
          <li key={l.id}>{l.name}</li>
        ))} 
      </ul>
    </div>
  );
}
