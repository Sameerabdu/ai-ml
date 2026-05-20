import { useState } from "react";
import "./App.css";
import axios from "axios";

function App() {
  const [formData, setFormData] = useState({
    pclass: "1",
    sex: "",
    age: "",
    fare: "",
    family: "",
    child: ""
  });

  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState("");

  const handleChange = (e) => {
    const { name, value } = e.target;

    if (name === "family") {
      const size = parseInt(value) || 0;

      setFormData({
        ...formData,
        family: value,
        child: size > 1 ? "" : ""
      });
    } else {
      setFormData({ ...formData, [name]: value });
    }
  };

  const onsubmit = async () => {
    try {
      setLoading(true);
      setResult("");

      const payload = {
        Pclass: parseInt(formData.pclass),
        Age: parseInt(formData.age),
        Fare: parseInt(formData.fare),
        FamilySize: parseInt(formData.family),
        IsAlone: parseInt(formData.family) < 1 ? 1 : 0,
        Child: parseInt(formData.child) || 0,
        Sex_female: formData.sex === "female",
        Sex_male: formData.sex === "male"
      };

      const rs = await axios.post(
        "http://localhost:8000/titanicship",
        payload
      );

      if (rs.data["saved Life"] === 1) {
        setResult("Alive ✅");
      } else {
        setResult("Dead ❌");
      }
    } catch (e) {
      console.log(e);
      setResult("Error occurred");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <h1>Find your Friend is alive or Dead</h1>

      <div className="form-container">
        <label>Choose a Deck:</label>
        <select name="pclass" value={formData.pclass} onChange={handleChange}>
          <option value="1">1</option>
          <option value="2">2</option>
          <option value="3">3</option>
          <option value="4">4</option>
          <option value="5">5</option>
        </select>

        <div className="radio-group">
          <label>
            <input
              type="radio"
              name="sex"
              value="male"
              onChange={handleChange}
            />
            Male
          </label>

          <label>
            <input
              type="radio"
              name="sex"
              value="female"
              onChange={handleChange}
            />
            Female
          </label>
        </div>

        <label>Age</label>
        <input
          type="number"
          name="age"
          value={formData.age}
          onChange={handleChange}
        />

        <label>Fare</label>
        <input
          type="number"
          name="fare"
          value={formData.fare}
          onChange={handleChange}
        />

        <label>Family Size</label>
        <input
          type="number"
          name="family"
          value={formData.family}
          onChange={handleChange}
        />

        {parseInt(formData.family) > 1 && (
          <input
            type="number"
            placeholder="Child Age"
            value={formData.child}
            onChange={(e) =>
              setFormData({ ...formData, child: e.target.value })
            }
          />
        )}

        <input type="submit" value="Submit" onClick={onsubmit} />

        {/* ✅ Loader */}
        {loading && <p style={{ color: "blue" }}>Loading...</p>}

        {/* ✅ Result */}
        {result && <h2 style={{textAlign:"center"}}>{result}</h2>}
      </div>
    </div>
  );
}

export default App;