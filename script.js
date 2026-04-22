async function sendChat() {
    // 1. Grab our elements from the HTML
    const inputField = document.getElementById("user-input");
    const sendButton = document.querySelector("button"); 
    const outputText = document.getElementById("chat-output");

    const userInput = inputField.value;
    if (!userInput) return; // Don't send empty questions!

    // --- START LOADING STATE ---
    sendButton.innerText = "Writing...";
    sendButton.disabled = true;
    outputText.innerText = "The poet is thinking...";
    // ---------------------------

    try {
        const response = await fetch("http://127.0.0.1:8000/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ "question": userInput })
        });

        const data = await response.json();
        
        // Update with the actual poem
        outputText.innerText = data.poem;
        inputField.value = ""; // Clear the box for the next question

    } catch (error) {
        outputText.innerText = "Alas, the ink has dried (Error connecting to server).";
    } finally {
        // --- END LOADING STATE ---
        sendButton.innerText = "Send";
        sendButton.disabled = false;
        // -------------------------
    }
}