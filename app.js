const API = "https://YOUR-BACKEND.onrender.com/chat";

const chat = document.getElementById("chat");

function addMessage(text, type){
  const div = document.createElement("div");
  div.className = "bubble " + type;
  div.innerText = text;
  chat.appendChild(div);
}

async function send(){
  const input = document.getElementById("input");
  const text = input.value;

  addMessage(text, "user");

  const res = await fetch(API, {
    method: "POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify({message:text})
  });

  const data = await res.json();

  addMessage(data.response, "bot");
  speak(data.response);

  input.value = "";
}

function speak(text){
  const u = new SpeechSynthesisUtterance(text);
  speechSynthesis.speak(u);
}

function startVoice(){
  const rec = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
  rec.start();

  rec.onresult = (e)=>{
    document.getElementById("input").value = e.results[0][0].transcript;
    send();
  };
}
