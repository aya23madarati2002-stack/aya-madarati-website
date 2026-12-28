document.body.insertAdjacentHTML("beforeend", `
<button class="chat-toggle" type="button">KI-Assistent</button>
<div class="chat-box" hidden>
  <div class="chat-log"><p>Hallo! Ich bin ein KI-Assistent. Bitte geben Sie keine vertraulichen Daten ein.</p></div>
  <form><input placeholder="Ihre Frage" maxlength="500" required><button>Senden</button></form>
</div>`);

const box = document.querySelector(".chat-box");
const log = box.querySelector(".chat-log");
const input = box.querySelector("input");

document.querySelector(".chat-toggle").onclick = () => box.hidden = !box.hidden;

function add(text, cls) {
  const p = document.createElement("p");
  p.textContent = text;
  p.className = cls;
  log.append(p);
  log.scrollTop = log.scrollHeight;
  return p;
}

box.querySelector("form").onsubmit = async (e) => {
  e.preventDefault();
  const message = input.value.trim();
  if (!message) return;
  input.value = "";
  add(message, "me");
  const answer = add("Einen Moment …", "");
  try {
    const res = await fetch("https://aya-chat.ayamdf9.workers.dev", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message })
    });
    if (!res.ok) throw new Error(res.status);
    answer.textContent = (await res.json()).reply;
  } catch {
    answer.textContent = "Der Assistent ist gerade nicht erreichbar.";
  }
};