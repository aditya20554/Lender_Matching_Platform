import { useState } from "react";
import { createLender } from "../api";

export default function CreateLender({ onCreated }) {
  const [name, setName] = useState("");
  const [msg, setMsg] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await createLender({ name });
      setMsg("Lender created ✅");
      setName("");
      onCreated(); // refresh list
    } catch (err) {
      setMsg("Error creating lender ❌");
    }
  };

  return (
    <div className="border p-4 rounded">
      <h2 className="text-xl mb-2">Create Lender</h2>

      <form onSubmit={handleSubmit} className="space-y-2">
        <input
          value={name}
          onChange={(e) => setName(e.target.value)}
          placeholder="Lender name"
          className="border p-2 w-full"
        />

        <button className="bg-blue-600 text-white px-4 py-2 rounded">
          Add Lender
        </button>
      </form>

      {msg && <p className="mt-2">{msg}</p>}
    </div>
  );
}
