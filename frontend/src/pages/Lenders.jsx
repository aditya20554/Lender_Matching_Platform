import { useState } from "react";
import LenderList from "./LenderList";
import CreateLender from "./CreateLender";

export default function Lenders() {
  const [refresh, setRefresh] = useState(0);

  return (
    <div>
      <h2>Lenders</h2>
      <CreateLender onCreated={() => setRefresh((x) => x + 1)} />
      <div style={{ marginTop: 20 }}>
        <LenderList refresh={refresh} />
      </div>
    </div>
  );
}
