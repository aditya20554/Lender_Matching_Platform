import { useState } from "react";
import { createLender } from "../api";

export default function CreateLender({ onCreated }) {
  const [name, setName] = useState("");
  const [msg, setMsg] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setMsg("");
    try {
      if (!name.trim()) {
        setMsg("Name is required");
        return;
      }
      await createLender({ name });
      setMsg("Lender created ");
      setName("");
      onCreated?.();
    } catch (err) {
      console.error(err.response?.data || err);
      setMsg("Error creating lender ");
    }
  };

  return (
    <div>
      <h3>Create Lender</h3>
      <form onSubmit={handleSubmit}>
        <input
          value={name}
          onChange={(e) => setName(e.target.value)}
          placeholder="Lender name"
        />
        <button type="submit">Add Lender</button>
      </form>
      {msg && <p>{msg}</p>}
    </div>
  );
}
