import { useLocation } from "react-router-dom";

export default function Results() {
  const location = useLocation();
  const results = location.state || [];

  if (!results.length) {
    return <p>No underwriting results yet.</p>;
  }

  return (
    <div>
      <h2>Results</h2>
      {results.map((r, i) => (
        <div key={i}>
          <strong>{r.lender_name}</strong>
          <p>Status: {r.decision}</p>
          <p>Rate: {r.interest_rate}%</p>
        </div>
      ))}
    </div>
  );
}
