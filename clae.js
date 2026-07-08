const BACKEND_URL = 'http://127.0.0.1:8000'; 

let sessionId = "";
let accumulatedText = "";

function generateSessionId() {
    return "SIM_" + Math.random().toString(36).substr(2, 9);
}

function startSession() {
    sessionId = generateSessionId();
    accumulatedText = ""; 
    document.getElementById('dialerView').style.display = 'none';
    document.getElementById('ussdDialog').style.display = 'block';
    makeRequest("");
}

function sendInput() {
    const inputField = document.getElementById('userInput');
    const nextValue = inputField.value.trim();
    
    if (nextValue === "") return;

    accumulatedText = accumulatedText === "" ? nextValue : `${accumulatedText}*${nextValue}`;
    inputField.value = "";
    
    makeRequest(accumulatedText);
}

function makeRequest(textPayload) {
    document.getElementById('menuText').innerText = "Sending request...";
    
    const formData = new URLSearchParams();
    formData.append('sessionId', sessionId);
    formData.append('phoneNumber', '+254700000000');
    formData.append('serviceCode', document.getElementById('serviceCode').value);
    formData.append('text', textPayload);

    fetch(BACKEND_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: formData
    })
    .then(res => res.text())
    .then(data => {
        handleResponse(data);
    })
    .catch(err => {
        document.getElementById('menuText').innerText = "Error connecting to backend.\nCheck your server logs or CORS configuration.";
        console.error(err);
    });
}

function handleResponse(response) {
    const cleanedResponse = response.trim();
    
    if (cleanedResponse.startsWith("CON")) {
        document.getElementById('menuText').innerText = cleanedResponse.replace("CON", "").trim();
        document.getElementById('userInput').style.display = 'block';
    } else if (cleanedResponse.startsWith("END")) {
        document.getElementById('menuText').innerText = cleanedResponse.replace("END", "").trim();
        document.getElementById('userInput').style.display = 'none';
        setTimeout(resetSimulator, 10000);
    } else {
        document.getElementById('menuText').innerText = cleanedResponse;
    }
}

function resetSimulator() {
    document.getElementById('dialerView').style.display = 'flex';
    document.getElementById('ussdDialog').style.display = 'none';
    document.getElementById('userInput').value = "";
}
