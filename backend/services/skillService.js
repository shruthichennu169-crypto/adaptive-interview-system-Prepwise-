
const ML_API_URL = "http://127.0.0.1:8000";

const extractSkills = async (text) => {
    if (!text || typeof text !== "string" || !text.trim()) {
        throw new Error("Resume text is required.");
    }

    const response = await fetch(`${ML_API_URL}/extract`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ text }),
        signal: AbortSignal.timeout(60000)
    });

    if (!response.ok) {
        throw new Error(`ML service returned status ${response.status}`);
    }

    return await response.json();
};

module.exports = { extractSkills };
