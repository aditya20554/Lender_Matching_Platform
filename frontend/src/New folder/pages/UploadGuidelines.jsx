import { useState } from "react";
import api from "../api";

export default function UploadGuidelines() {
  const [file, setFile] = useState(null);
  const [lenderId, setLenderId] = useState("");

  const upload = async () => {
    const formData = new FormData();
    formData.append("file", file);

    await api.post(
      `/lenders/${lenderId}/upload-guidelines`,
      formData,
      { headers: { "Content-Type": "multipart/form-data" } }
    );

    alert("Uploaded");
  };

  return (
    <div>
      <h2>Upload Guidelines</h2>
      <input
        placeholder="Lender ID"
        value={lenderId}
        onChange={(e) => setLenderId(e.target.value)}
      />
      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button onClick={upload}>Upload</button>
    </div>
  );
}
