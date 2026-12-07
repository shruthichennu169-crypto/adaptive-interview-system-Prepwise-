
const mongoose = require("mongoose");

const questionSchema = new mongoose.Schema(
    {
        topic: {
            type: mongoose.Schema.Types.ObjectId,
            ref: "Topic",
            required: true,
            index: true
        },

        title: {
            type: String,
            required: true,
            trim: true,
            maxlength: 200
        },

        slug: {
            type: String,
            required: true,
            trim: true,
            lowercase: true
        },

        description: {
            type: String,
            required: true,
            trim: true
        },

        difficulty: {
            type: String,
            enum: ["Easy", "Medium", "Hard"],
            required: true
        },

        type: {
            type: String,
            enum: ["mcq", "coding", "descriptive"],
            required: true
        },

        options: {
            type: [
                {
                    text: {
                        type: String,
                        required: true,
                        trim: true
                    }
                }
            ],
            default: []
        },

        // Keep correct answers on the backend.
        // Never send this field to the frontend.
        correctAnswer: {
            type: Number,
            default: null,
            select: false
        },

        testCases: {
            type: [
                {
                    input: {
                        type: String,
                        default: ""
                    },
                    expectedOutput: {
                        type: String,
                        default: ""
                    },
                    isHidden: {
                        type: Boolean,
                        default: false
                    }
                }
            ],
            default: []
        },

        explanation: {
            type: String,
            default: "",
            select: false
        },

        tags: {
            type: [String],
            default: []
        },

        order: {
            type: Number,
            default: 0,
            min: 0
        },

        isActive: {
            type: Boolean,
            default: true
        }
    },
    {
        timestamps: true
    }
);

// A question slug must be unique within its topic.
questionSchema.index(
    { topic: 1, slug: 1 },
    { unique: true }
);

module.exports =
    mongoose.models.Question ||
    mongoose.model("Question", questionSchema);
