
const mongoose = require("mongoose");

const submissionSchema = new mongoose.Schema(
    {
        student: {
            type: mongoose.Schema.Types.ObjectId,
            ref: "User",
            required: true,
            index: true
        },

        question: {
            type: mongoose.Schema.Types.ObjectId,
            ref: "Question",
            required: true,
            index: true
        },

        submittedAnswer: {
            type: mongoose.Schema.Types.Mixed,
            required: true
        },

        status: {
            type: String,
            enum: ["pending", "accepted", "rejected"],
            default: "pending",
            index: true
        },

        isCorrect: {
            type: Boolean,
            default: false
        },

        score: {
            type: Number,
            default: 0,
            min: 0,
            max: 100
        },

        feedback: {
            type: String,
            default: ""
        },

        evaluatedAt: {
            type: Date,
            default: null
        }
    },
    {
        timestamps: true
    }
);

// Efficiently retrieve a student's submissions for a question.
submissionSchema.index({
    student: 1,
    question: 1,
    status: 1
});

module.exports =
    mongoose.models.Submission ||
    mongoose.model("Submission", submissionSchema);
