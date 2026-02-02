import { Link } from "react-router-dom";

export default function Layout({ children }) {
  return (
    <div style={{ padding: 20 }}>
      <nav style={{ marginBottom: 20 }}>
        <Link to="/">Application</Link> |{"   "}
        <Link to="/application-detail">Application Detail</Link> |{"   "}
        <Link to="/lenders">Lenders</Link> |{"   "}
        <Link to="/rules">Add Rule</Link> |{"   "}
        <Link to="/guidelines">Upload Guidelines</Link> |{"   "}
        <Link to="/results">Results</Link>

        
      </nav>
      {children}
    </div>
  );
}
