import { useEffect, useState } from "react";
import api from "../services/api";

function AISuggestions() {

  const [suggestions, setSuggestions] = useState([]);

  useEffect(() => {

    api.get("/ai/suggestions")
      .then((response) => {
        setSuggestions(response.data);
      });

  }, []);

  return (
    <div>

      <h2>AI Suggestions</h2>

      {suggestions.map((item, index) => (

        <div key={index}>

          <p>Device ID: {item.device_id}</p>

          <p>Issue: {item.issue}</p>

          <p>Suggested Fix: {item.suggested_fix}</p>

          <p>Confidence: {item.confidence}</p>

          <hr />

        </div>

      ))}

    </div>
  );

}

export default AISuggestions;