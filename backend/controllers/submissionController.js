
const mongoose = require("mongoose");
const Question = require("../models/Question");
const Submission = require("../models/Submission");

// Submit and evaluate a student's answer
const submitAnswer = async (req, res, next) => {
    try {
        const { questionId, answer } = req.body;

        // 1. Validate question ID
        if (!mongoose.isValidObjectId(questionId)) {
            return res.status(400).json({
                success: false,
                message: "Invalid question ID."
            });
        }

        // 2. Validate selected answer
        if (!Number.isInteger(answer) || answer < 0) {
            return res.status(400).json({
                success: false,
                message: "Please select a valid answer option."
            });
        }

        // 3. Find the active question
        const question = await Question.findOne({
            _id: questionId,
            isActive: true
        }).select("+correctAnswer");

        if (!question) {
            return res.status(404).json({
                success: false,
                message: "Question not found."
            });
        }

        // 4. Currently, only MCQ evaluation is supported
        if (question.type !== "mcq") {
            return res.status(422).json({
                success: false,
                message: "This question type requires a separate evaluator."
            });
        }

        // 5. Validate question configuration
        if (
            !question.options ||
            question.options.length === 0 ||
            question.correctAnswer === null ||
            question.correctAnswer === undefined ||
            question.correctAnswer >= question.options.length
        ) {
            return res.status(500).json({
                success: false,
                message: "Question evaluation is not configured correctly."
            });
        }

        if (answer >= question.options.length) {
            return res.status(400).json({
                success: false,
                message: "Selected option does not exist."
            });
        }

        // 6. Check whether the student has already solved this question
        const alreadySolved = await Submission.exists({
            student: req.user._id,
            question: question._id,
            status: "accepted"
        });

        // 7. Evaluate the submitted answer
        const isCorrect = answer === question.correctAnswer;

        // 8. Save the actual submission in MongoDB
        const submission = await Submission.create({
            student: req.user._id,
            question: question._id,
            submittedAnswer: answer,
            status: isCorrect ? "accepted" : "rejected",
            isCorrect,
            score: isCorrect ? 100 : 0,
            feedback: isCorrect
                ? "Correct answer!"
                : "Incorrect answer. Please try again.",
            evaluatedAt: new Date()
        });

        // 9. Return evaluation result
        return res.status(201).json({
            success: true,
            message: submission.feedback,
            result: {
                submissionId: submission._id,
                status: submission.status,
                isCorrect,
                score: submission.score,
                alreadySolved,
                newlySolved: isCorrect && !alreadySolved
            }
        });

    } catch (error) {
        next(error);
    }
};

// Export controller function
module.exports = { submitAnswer };
