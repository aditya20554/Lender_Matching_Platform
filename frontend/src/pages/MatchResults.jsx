export default function MatchResults({ results }) {
    if (!results || results.length === 0) {
      return <p>No match results available.</p>;
    }
  
    const eligible = results.filter(r => r.eligible);
    const rejected = results.filter(r => !r.eligible);
  
    return (
      <div>
        <h3>✅ Eligible Lenders</h3>
  
        {eligible.length === 0 && <p>No eligible lenders</p>}
  
        {eligible.map((r, idx) => (
          <div
            key={idx}
            style={{
              border: "1px solid green",
              padding: 10,
              marginBottom: 8,
            }}
          >
            <strong>{r.lender}</strong>
            <div>Score: {r.score}</div>
            {r.reason && <div>Notes: {r.reason}</div>}
          </div>
        ))}
  
        <h3 style={{ marginTop: 20 }}>❌ Rejected Lenders</h3>
  
        {rejected.length === 0 && <p>No rejected lenders</p>}
  
        {rejected.map((r, idx) => (
          <div
            key={idx}
            style={{
              border: "1px solid red",
              padding: 10,
              marginBottom: 8,
            }}
          >
            <strong>{r.lender}</strong>
            <div>Rejected</div>
            <div>Reason: {r.reason || "Criteria not met"}</div>
          </div>
        ))}
      </div>
    );
  }
  