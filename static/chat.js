// static/chat.js
(() => {
  const uploadForm = document.getElementById("upload-form");
  const pdfInput = document.getElementById("pdf-input");
  const uploadStatus = document.getElementById("upload-status");
  const askForm = document.getElementById("ask-form");
  const questionInput = document.getElementById("question-input");
  const chatBox = document.getElementById("chat-box");
  const clearBtn = document.getElementById("clear-history");
  const statusSpan = document.getElementById("status");

  const LS_KEY = "pi_chat_history_v1";
  const MAX_HISTORY = 50;

  function saveHistory(history) {
    localStorage.setItem(LS_KEY, JSON.stringify(history.slice(-MAX_HISTORY)));
  }
  function loadHistory() {
    try {
      const raw = localStorage.getItem(LS_KEY);
      return raw ? JSON.parse(raw) : [];
    } catch (e) {
      return [];
    }
  }

  function addUserMessage(text) {
    const el = document.createElement("div");
    el.className = "msg user";
    el.textContent = text;
    chatBox.appendChild(el);
    chatBox.scrollTop = chatBox.scrollHeight;
  }

  function addBotMessage() {
    const el = document.createElement("div");
    el.className = "msg bot";
    chatBox.appendChild(el);
    chatBox.scrollTop = chatBox.scrollHeight;
    return el;
  }

  function renderHistory() {
    chatBox.innerHTML = "";
    const history = loadHistory();
    history.forEach((entry) => {
      addUserMessage(entry.question);
      const botEl = addBotMessage();
      botEl.textContent = entry.answer;
    });
  }

  uploadForm.addEventListener("submit", async (ev) => {
    ev.preventDefault();
    if (!pdfInput.files || pdfInput.files.length === 0) {
      uploadStatus.textContent = "Choose a PDF first.";
      return;
    }
    const file = pdfInput.files[0];
    const fd = new FormData();
    fd.append("pdf", file);

    uploadStatus.textContent =
      "Uploading & ingesting... (this can take a few seconds)";
    try {
      const res = await fetch("/", { method: "POST", body: fd });
      const text = await res.text();
      uploadStatus.textContent = text;
      setTimeout(() => (uploadStatus.textContent = ""), 4000);
    } catch (err) {
      uploadStatus.textContent = "Upload failed: " + (err.message || err);
    }
  });

  askForm.addEventListener("submit", async (ev) => {
    ev.preventDefault();
    const question = questionInput.value.trim();
    if (!question) return;
    addUserMessage(question);
    questionInput.value = "";
    statusSpan.textContent = "Thinking...";

    const botEl = addBotMessage();
    let answer = "";

    try {
      const fd = new FormData();
      fd.append("question", question);

      const res = await fetch("/query", { method: "POST", body: fd });
      const reader = res.body.getReader();
      const decoder = new TextDecoder("utf-8");

      while (true) {
        const { done, value } = await reader.read();
        if (done) break;
        const chunk = decoder.decode(value, { stream: true });
        answer += chunk;
        botEl.textContent = answer;
        chatBox.scrollTop = chatBox.scrollHeight;
      }

      const history = loadHistory();
      history.push({ question, answer, ts: Date.now() });
      saveHistory(history);
      statusSpan.textContent = "";
    } catch (err) {
      botEl.textContent = "Error: " + (err.message || err);
      statusSpan.textContent = "";
    }
  });

  clearBtn.addEventListener("click", () => {
    localStorage.removeItem(LS_KEY);
    renderHistory();
  });

  renderHistory();
})();
