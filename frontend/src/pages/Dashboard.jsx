import { useEffect, useState } from "react";
import api from "../services/api";

function Dashboard() {

  const [data, setData] = useState(null);

  useEffect(() => {

    api.get("/dashboard")
      .then((response) => {
        setData(response.data);
      });

  }, []);

  if (!data) {
    return <div>Loading...</div>;
  }

  return (

    <div>

      <h2>Dashboard</h2>

      <h3>Status Counts</h3>

      <pre>
        {JSON.stringify(data.status_counts, null, 2)}
      </pre>

      <h3>Country Counts</h3>

      <pre>
        {JSON.stringify(data.country_counts, null, 2)}
      </pre>

    </div>

  );
}

export default Dashboard;