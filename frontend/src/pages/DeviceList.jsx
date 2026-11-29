import { useEffect, useState } from "react";
import api from "../services/api";

function DeviceList() {

  const [devices, setDevices] = useState([]);
  const [search, setSearch] = useState("");
  const [country, setCountry] = useState("");

  useEffect(() => {

    api.get(
      `/devices?search=${search}&country=${country}`
    )
    .then((response) => {
      setDevices(response.data);
    });

  }, [search, country]);

  return (

    <div>

      <h1>Asset Desk</h1>

      <input
        type="text"
        placeholder="Search Asset Tag"
        value={search}
        onChange={(e) => setSearch(e.target.value)}
      />

      <br /><br />

      <select
        value={country}
        onChange={(e) => setCountry(e.target.value)}
      >
        <option value="">All Countries</option>
        <option value="Germany">Germany</option>
        <option value="India">India</option>
        <option value="United Kingdom">United Kingdom</option>
        <option value="United States">United States</option>
      </select>

      <br /><br />

      {devices.map((device) => (

        <div key={device.id}>
          {device.asset_tag}
          {" | "}
          {device.device_type}
          {" | "}
          {device.country}
          {" | "}
          {device.status}
        </div>

      ))}

    </div>

  );
}

export default DeviceList;