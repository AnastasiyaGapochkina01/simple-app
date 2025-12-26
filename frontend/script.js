const CONFIG = window.__CONFIG__ || {};
const API_HOST = CONFIG.API_HOST ?? "http://localhost:8000";
const PUBLIC_HOST = CONFIG.PUBLIC_HOST ?? "http://localhost:8000";

function goTo(path) {
  window.open(`${PUBLIC_HOST}/${path}`, "_blank");
}

async function checkBackend() {
  const content = document.getElementById("content");
  content.innerHTML = "<p>Checking backend status...</p>";

  try {
    const result = await fetch(`${API_HOST}/health`);
    const text = await result.text();
    const statusColor = text.includes("ALIVE") ? "#00ff9f" : "#ff0033";
    content.innerHTML = `
      <div style="margin-top: 30px; font-size: 24px; color: ${statusColor};">
        Backend status: ${text}
      </div>
    `;
  } catch (err) {
    content.innerHTML = `
      <div style="margin-top: 30px; font-size: 24px; color: #ff0033;">
        Backend status: UNREACHABLE
      </div>
    `;
  }
}

function showInfo() {
    document.getElementById("content").innerHTML = `
      <p>Project: anetsesia.tech</p>
      <p>Department: EDU</p>
      <p>Version: latest</p>
    `;
  }

