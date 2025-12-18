import { useState } from "react";

const API = import.meta.env.VITE_API_URL;

export default function App() {
  const [resumeText, setResumeText] = useState("");
  const [jdText, setJdText] = useState("");
  const [result, setResult] = useState(null);

  async function uploadResume(e) {
    const file = e.target.files[0];
    const form = new FormData();
    form.append("file", file);

    const res = await fetch(`${API}/upload-resume`, {
      method: "POST",
      body: form,
    });

    const data = await res.json();
    setResumeText(data.resume_text || "");
  }

  async function analyze() {
    const res = await fetch(`${API}/resume-recommendations`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        resume_text: resumeText,
        jd_text: jdText,
      }),
    });

    const data = await res.json();
    setResult(data);
  }

  return (
    <div style={{ maxWidth: 900, margin: "40px auto", fontFamily: "Arial" }}>
      <h1>AI Job Assistant</h1>

      <h3>Upload Resume (PDF)</h3>
      <input type="file" accept=".pdf" onChange={uploadResume} />

      <h3>Job Description</h3>
      <textarea
        rows={8}
        style={{ width: "100%" }}
        placeholder="Paste job description here..."
        onChange={(e) => setJdText(e.target.value)}
      />

      <br />
      <button onClick={analyze} style={{ marginTop: 10 }}>
        Analyze Resume
      </button>

      {result && (
        <>
          <h3>Missing Skills</h3>
          <ul>
            {result.missing_skills.map((s) => (
              <li key={s}>{s}</li>
            ))}
          </ul>
        </>
      )}
    </div>
  );
}

