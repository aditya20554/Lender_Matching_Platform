import { useState } from "react";
import api from "../api";

export default function AddRule() {
  const [rule, setRule] = useState({
    lender_id: "",
    field: "",
    operator: ">=",
    value: "",
    is_hard_rule: true,
    weight: 0,
    reason: "",
  });

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setRule((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
  };

  const parseValue = (operator, raw) => {
    if (operator === "in" || operator === "not_in") {
      return String(raw)
        .split(",")
        .map((v) => v.trim())
        .filter(Boolean);
    }

    // booleans
    if (raw === "true") return true;
    if (raw === "false") return false;

    // numbers if possible
    const num = Number(raw);
    if (!Number.isNaN(num) && raw !== "") return num;

    // otherwise string
    return raw;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const payload = {
        ...rule,
        lender_id: Number(rule.lender_id),
        weight: Number(rule.weight || 0),
        value: parseValue(rule.operator, rule.value),
      };

      const res = await api.post("/lenders/rules", payload);
      alert(`Rule added ✅ (ID: ${res.data.rule.id})`);

      setRule({
        lender_id: "",
        field: "",
        operator: ">=",
        value: "",
        is_hard_rule: true,
        weight: 0,
        reason: "",
      });
    } catch (err) {
      console.error(err.response?.data || err);
      alert("Error adding rule ❌ (check console)");
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <h2>Add Policy Rule</h2>

      <div>
        <label>Lender ID:</label>
        <input
          type="number"
          name="lender_id"
          value={rule.lender_id}
          onChange={handleChange}
          required
        />
      </div>

      <div>
        <label>Field:</label>
        <input
          type="text"
          name="field"
          value={rule.field}
          onChange={handleChange}
          required
          placeholder="fico_score / years_in_business / paynet_score / equipment_type ..."
        />
      </div>

      <div>
        <label>Operator:</label>
        <select name="operator" value={rule.operator} onChange={handleChange}>
          <option value=">=">&gt;=</option>
          <option value="<=">&lt;=</option>
          <option value=">">&gt;</option>
          <option value="<">&lt;</option>
          <option value="==">==</option>
          <option value="in">in</option>
          <option value="not_in">not_in</option>
        </select>
      </div>

      <div>
        <label>Value:</label>
        <input
          type="text"
          name="value"
          value={rule.value}
          onChange={handleChange}
          required
        />
        <small>
          For in/not_in: comma-separated values. For booleans: true/false.
        </small>
      </div>

      <div>
        <label>Is Hard Rule:</label>
        <input
          type="checkbox"
          name="is_hard_rule"
          checked={rule.is_hard_rule}
          onChange={handleChange}
        />
      </div>

      <div>
        <label>Weight:</label>
        <input
          type="number"
          name="weight"
          value={rule.weight}
          onChange={handleChange}
        />
      </div>

      <div>
        <label>Reason:</label>
        <input
          type="text"
          name="reason"
          value={rule.reason}
          onChange={handleChange}
        />
      </div>

      <button type="submit">Add Rule</button>
    </form>
  );
}
