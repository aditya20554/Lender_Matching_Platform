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
    term_months: "",
    equipment_type: "",
    equipment_year: "",

    fico_score: "",
    has_bankruptcy_last_7_years: false,
    has_recent_delinquency: false,

    paynet_score: "",
    trade_lines_count: "",
  });

  const [msg, setMsg] = useState("");
  const navigate = useNavigate();

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setForm((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
  };

  const handleSubmit = async () => {
    setMsg("");
    try {
      if (!form.fico_score) {
        setMsg("FICO score is required.");
        return;
      }
      if (!form.amount) {
        setMsg("Loan amount is required.");
        return;
      }

      const payload = {
        business: {
          industry: form.industry,
          state: form.state,
          years_in_business: form.years_in_business ? Number(form.years_in_business) : null,
          annual_revenue: form.annual_revenue ? Number(form.annual_revenue) : null,
        },
        loan: {
          amount: Number(form.amount),
          term_months: form.term_months ? Number(form.term_months) : null,
          equipment_type: form.equipment_type || null,
          equipment_year: form.equipment_year ? Number(form.equipment_year) : null,
        },
        guarantor: {
          fico_score: Number(form.fico_score),
          has_bankruptcy_last_7_years: !!form.has_bankruptcy_last_7_years,
          has_recent_delinquency: !!form.has_recent_delinquency,
        },
        business_credit: {
          paynet_score: form.paynet_score ? Number(form.paynet_score) : null,
          trade_lines_count: form.trade_lines_count ? Number(form.trade_lines_count) : 0,
        },
      };

      const res = await api.post("/applications", payload);
      const loanRequestId = res.data.loan_request.id;

      setMsg(`Application created  loan_request_id=${loanRequestId}`);
      // navigate(`/underwriting/${loanRequestId}`);
    } catch (err) {
      console.error(err.response?.data || err);
      setMsg("Error creating application  (check console)");
    }
  };

  return (
    <div>
      <h2>Create Application</h2>

      <h4>Business</h4>
      <input name="industry" placeholder="industry" value={form.industry} onChange={handleChange} />
      <input name="state" placeholder="state" value={form.state} onChange={handleChange} />
      <input name="years_in_business" placeholder="years_in_business" value={form.years_in_business} onChange={handleChange} />
      <input name="annual_revenue" placeholder="annual_revenue" value={form.annual_revenue} onChange={handleChange} />

      <h4>Loan</h4>
      <input name="amount" placeholder="loan amount" value={form.amount} onChange={handleChange} />
      <input name="term_months" placeholder="term_months" value={form.term_months} onChange={handleChange} />
      <input name="equipment_type" placeholder="equipment_type" value={form.equipment_type} onChange={handleChange} />
      <input name="equipment_year" placeholder="equipment_year" value={form.equipment_year} onChange={handleChange} />

      <h4>Guarantor (required)</h4>
      <input name="fico_score" placeholder="fico_score" value={form.fico_score} onChange={handleChange} />

      <label>
        <input
          type="checkbox"
          name="has_bankruptcy_last_7_years"
          checked={form.has_bankruptcy_last_7_years}
          onChange={handleChange}
        />
        Bankruptcy last 7 years
      </label>

      <label>
        <input
          type="checkbox"
          name="has_recent_delinquency"
          checked={form.has_recent_delinquency}
          onChange={handleChange}
        />
        Recent delinquency
      </label>

      <h4>Business Credit (optional)</h4>
      <input name="paynet_score" placeholder="paynet_score" value={form.paynet_score} onChange={handleChange} />
      <input name="trade_lines_count" placeholder="trade_lines_count" value={form.trade_lines_count} onChange={handleChange} />

      <button onClick={handleSubmit}>Submit</button>

      {msg && <p>{msg}</p>}
    </div>
  );
}
