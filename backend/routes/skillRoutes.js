
const express = require("express");
const router = express.Router();

const { extractSkills } = require("../services/skillService");

router.post("/extract", async (req, res, next) => {
    try {
        const { text } = req.body;

        if (!text || typeof text !== "string" || !text.trim()) {
            return res.status(400).json({
                success: false,
                message: "Resume text is required."
            });
        }

        const result = await extractSkills(text);

        return res.status(200).json({
            success: true,
            ...result
        });

    } catch (error) {
        next(error);
    }
});

module.exports = router;
