document.addEventListener("DOMContentLoaded", () => {
    const symptomsInput = document.getElementById("symptomsInput");
    const checkSymptomsBtn = document.getElementById("checkSymptomsBtn");
    const resultText = document.getElementById("resultText");
    const loadingSpinner = document.getElementById("loading");

    checkSymptomsBtn.addEventListener("click", async () => {
        const symptoms = symptomsInput.value.trim();
        if (!symptoms) {
            alert("Please enter your symptoms.");
            return;
        }

        resultText.textContent = "";
        loadingSpinner.style.display = "block";
        checkSymptomsBtn.disabled = true;

        try {
            const response = await fetch("http://127.0.0.1:5000/check_symptoms", { // Assuming backend runs on 5000
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({ symptoms: symptoms }),
            });

            const data = await response.json();

            if (response.ok) {
                resultText.textContent = data.result;
            } else {
                resultText.textContent = `Error: ${data.error || "Something went wrong."}`;
            }
        } catch (error) {
            console.error("Fetch error:", error);
            resultText.textContent = "Could not connect to the backend API. Please ensure it is running.";
        } finally {
            loadingSpinner.style.display = "none";
            checkSymptomsBtn.disabled = false;
        }
    });
});

