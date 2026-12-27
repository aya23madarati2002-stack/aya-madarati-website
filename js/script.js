async function sendMessage(message) {
    try {
        const response = await fetch("http://127.0.0.1:5000/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        if (!response.ok) {
            throw new Error("Fehler bei der Serveranfrage");
        }

        const data = await response.json();

        return data.reply;

    } catch (error) {
        console.error("Fehler:", error);
        return "Es ist ein Fehler aufgetreten.";
    }
}