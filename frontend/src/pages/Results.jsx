import { useEffect, useState } from "react";
import { useParams, Link } from "react-router-dom";
import { fetchResults } from "../api";
import MatchResults from "./MatchResults";

export default function Results() {
  const { applicationId } = useParams();
  const [data, setData] = useState(null);
  const [msg, setMsg] = useState("");

  useEffect(() => {
    const loadResults = async () => {
      try {
        const res = await fetchResults(Number(applicationId));
        setData(res.data);
      } catch (err) {
        setMsg("No results found. Please run underwriting first.");
      }
    };

    loadResults();
  }, [applicationId]);

  if (msg) {
    return (
      <div>
        <p>{msg}</p>
        <Link to={`/underwriting/${applicationId}`}>
          Run underwriting
        </Link>
      </div>
    );
  }

  if (!data) return <p>Loading...</p>;

  return (
    <div>
      <h2>Match Results</h2>
      <p>Application ID: {applicationId}</p>

      <MatchResults results={data.results} />
    </div>
  );
}
