import React, { useState } from "react";
import axios from "axios";

function App() {
  const [formData, setFormData] = useState({
    customer_id: "",
    amount: "",
    timestamp: "",
    merchant_id: "",
    gender: "M",
    age_group: "26-35",
    zipcodeOri: "",
    zipMerchant: "",
    category: "grocery"
  });

  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setResult(null);

    try {
      const res = await axios.post("http://localhost:5006/predict", formData);
      setResult(res.data);
    } catch (err) {
      console.error(err);
      setError("Backend error. Check Flask server.");
    }
  };

  const getRiskStyle = (risk) => {
    if (risk === "High") return { color: "red", fontWeight: "bold" };
    if (risk === "Medium") return { color: "orange", fontWeight: "bold" };
    return { color: "green", fontWeight: "bold" };
  };

  return (
    <div style={{ padding: "30px", fontFamily: "Arial" }}>
      <h2>💳 Fraud Detection System</h2>

      <form onSubmit={handleSubmit}>
        <input name="customer_id" placeholder="Customer ID" onChange={handleChange} /><br /><br />
        <input name="amount" placeholder="Amount" onChange={handleChange} /><br /><br />
        <input name="timestamp" placeholder="2026-01-24T14:30:00" onChange={handleChange} /><br /><br />
        <input name="merchant_id" placeholder="Merchant ID" onChange={handleChange} /><br /><br />

        <select name="gender" onChange={handleChange}>
          <option value="M">Male</option>
          <option value="F">Female</option>
        </select><br /><br />

        <select name="age_group" onChange={handleChange}>
          <option value="19-25">19-25</option>
          <option value="26-35">26-35</option>
          <option value="36-45">36-45</option>
          <option value="46-55">46-55</option>
        </select><br /><br />

        <input name="zipcodeOri" placeholder="Customer Zipcode" onChange={handleChange} /><br /><br />
        <input name="zipMerchant" placeholder="Merchant Zipcode" onChange={handleChange} /><br /><br />

        <select name="category" onChange={handleChange}>
          <option value="grocery">Grocery</option>
          <option value="electronics">Electronics</option>
          <option value="fashion">Fashion</option>
          <option value="fuel">Fuel</option>
          <option value="travel">Travel</option>
        </select><br /><br />

        <button type="submit">Predict</button>
      </form>

      {error && <p style={{ color: "red" }}>{error}</p>}

      {result && (
        <div style={{ marginTop: "20px", border: "1px solid #ccc", padding: "15px", borderRadius: "8px" }}>
          <h3>Prediction Result</h3>

          <p>
            <b>Fraud Probability:</b>{" "}
            {(result.fraud_probability * 100).toFixed(2)}%
          </p>

          <p>
            <b>Risk Level:</b>{" "}
            <span style={getRiskStyle(result.risk_level)}>
              {result.risk_level}
            </span>
          </p>

          <p><b>Recommended Action:</b> {result.recommended_action}</p>

          {result.reasons && (
            <>
              <h4>Why this decision?</h4>
              <ul>
                {result.reasons.map((reason, index) => (
                  <li key={index}>{reason}</li>
                ))}
              </ul>
            </>
          )}
        </div>
      )}
    </div>
  );
}

export default App;
