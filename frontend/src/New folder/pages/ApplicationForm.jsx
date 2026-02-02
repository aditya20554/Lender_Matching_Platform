import { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../api";

export default function ApplicationForm() {
  const [form, setForm] = useState({
    industry: "",
    state: "",
    years_in_business: "",
    annual_revenue: "",
    amount: "",
    term_months: "",   // 👈 ADD
    equipment_type: "",
    equipment_year: "",
  });
  
  const navigate = useNavigate();

  const handleChange = (e) => {
    const { name, value } = e.target;
    setForm((prev) => ({
      ...prev,
      [name]: value,
    }));
  };
  

  const handleSubmit = async () => {
    const payload = {
      business: {
        industry: form.industry,
        state: form.state,
        years_in_business: Number(form.years_in_business),
        annual_revenue: Number(form.annual_revenue),
      },
      loan: {
        business_id: 1, // 
        amount: Number(form.amount),
        term_months: Number(form.term_months), // 
        equipment_type: form.equipment_type,
        equipment_year: Number(form.equipment_year),
      },
    };
    
    console.log("RAW FORM:", form);
    console.log("PAYLOAD:", payload);
    const res = await api.post("/applications/", payload);
    navigate(`/underwriting/${res.data.application_id || 1}`);
  };

  return (
    <div>
      <h2>Create Application</h2>
      {Object.keys(form).map((key) => (
        <input
          key={key}
          name={key}
          placeholder={key}
          value={form[key]}
          onChange={handleChange}
        />
      ))}
      <button onClick={handleSubmit}>Submit</button>
    </div>
  );
}
