    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    const recognition = new SpeechRecognition();
    recognition.continuous = true;
    recognition.interimResults = true;
    recognition.lang = "en-IN";   
    recognition.maxAlternatives = 3;

    let finalText = "";

    recognition.onresult = (event) => {
        let interimText = "";
        for (let i = event.resultIndex; i < event.results.length; i++) {
            const transcript = event.results[i][0].transcript;
            if (event.results[i].isFinal) {
                finalText += transcript + " ";
            } else {
                interimText += transcript;
            }
        }
        document.getElementById("live_text").innerText = finalText + interimText;
        document.getElementById("user_input").value = finalText + interimText;
    };

    function startRecognition() {
        finalText = "";
        recognition.start();
    }

    function stopRecognition() {
        recognition.stop();
    }