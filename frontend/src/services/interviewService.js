
import api from "./api";

const extractResumeSkills = async (text) => {
  if (!text || typeof text !== "string" || !text.trim()) {
    throw new Error("Please provide resume text.");
  }

  const response = await api.post("/skills/extract", {
    text: text.trim(),
  });

  return response.data;
};

const interviewService = {
  extractResumeSkills,
};

export default interviewService;
