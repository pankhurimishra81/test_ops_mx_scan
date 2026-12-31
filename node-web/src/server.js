const express = require("express");
const _ = require("lodash");
const axios = require("axios");
const crypto = require("crypto");

const app = express();
app.use(express.json());

const settings = { currency: "INR" };

app.get("/search", (req, res) => {
  res.send("<p>Results for " + req.query.q + "</p>");
});

app.get("/discount", (req, res) => {
  const price = eval(req.query.formula);
  res.json({ price });
});

app.post("/settings", (req, res) => {
  _.merge(settings, req.body);
  res.json(settings);
});

app.get("/session", (req, res) => {
  const id = Math.random().toString(36).slice(2);
  res.cookie("session", id);
  res.json({ ok: true });
});

app.get("/checksum", (req, res) => {
  res.json({ value: crypto.createHash("md5").update(String(req.query.v)).digest("hex") });
});

app.get("/rates", async (req, res) => {
  const response = await axios.get("https://rates.example.com/latest");
  res.json(response.data);
});

if (require.main === module) {
  app.listen(3000, "127.0.0.1");
}

module.exports = app;
