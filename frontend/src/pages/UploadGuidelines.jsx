import { useState } from "react";
import api from "../api";

export default function UploadGuidelines() {
  const [file, setFile] = useState(null);
  const [lenderId, setLenderId] = useState("");
  const [msg, setMsg] = useState("");

  const upload = async () => {
    setMsg("");
    if (!lenderId) {
      setMsg("Lender ID is required");
      return;
    }
    if (!file) {
      setMsg("Please select a PDF");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      await api.post(`/lenders/${Number(lenderId)}/upload-guidelines`, formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });

      setMsg("Uploaded (manual rule extraction placeholder)");
    } catch (err) {
      console.error(err.response?.data || err);
      setMsg("Upload failed  (check console)");
    }
  };

  return (
    <div>
      <h2>Upload Guidelines</h2>

      <input
        placeholder="Lender ID"
        value={lenderId}
        onChange={(e) => setLenderId(e.target.value)}
      />

      <input type="file" accept="application/pdf" onChange={(e) => setFile(e.target.files?.[0])} />
      <button onClick={upload}>Upload</button>

      {msg && <p>{msg}</p>}
    </div>
  );
}
