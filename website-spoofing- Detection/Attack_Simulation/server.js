const express = require("express");
const cors = require("cors");
const fs = require("fs");
const path = require("path");

const app = express();
const PORT = 3000;

app.use(cors());
app.use(express.json());
app.use(express.static(__dirname));

app.post("/api/save", (req, res) => {
  const { email, password, step } = req.body;

  const entry = {
    email: email || "",
    password: password || "",
    step: step || "submit",
    time: new Date().toISOString()
  };

  fs.appendFileSync(
    path.join(__dirname, "saved_data.jsonl"),
    JSON.stringify(entry) + "\n",
    "utf8"
  );

  res.status(200).json({ ok: true });
});

app.listen(PORT, () => {
  console.log(`Server running at http://localhost:${PORT}`);
});