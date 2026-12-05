
const mongoose = require("mongoose");

const topicSchema = new mongoose.Schema(
    {
        subject: {
            type: mongoose.Schema.Types.ObjectId,
            ref: "Subject",
            required: true,
            index: true
        },

        title: {
            type: String,
            required: true,
            trim: true,
            maxlength: 150
        },

        slug: {
            type: String,
            required: true,
            trim: true,
            lowercase: true
        },

        description: {
            type: String,
            default: "",
            trim: true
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

// A topic slug must be unique within its course.
topicSchema.index(
    { subject: 1, slug: 1 },
    { unique: true }
);

module.exports =
    mongoose.models.Topic ||
    mongoose.model("Topic", topicSchema);
