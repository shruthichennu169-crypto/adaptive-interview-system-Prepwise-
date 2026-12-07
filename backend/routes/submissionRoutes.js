
const express = require("express");
const router = express.Router();

const authMiddleware = require("../middleware/authMiddleware");
const {
    submitAnswer
} = require("../controllers/submissionController");

// Submit an answer (login required)
router.post("/", authMiddleware, submitAnswer);

// Export router
module.exports = router;
