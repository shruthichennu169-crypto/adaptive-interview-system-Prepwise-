const mongoose = require("mongoose");
require("dotenv").config();

const connectDB = async () => {
    const maxRetries = 5;

    for (let attempt = 1; attempt <= maxRetries; attempt++) {
        try {
            await mongoose.connect(process.env.MONGODB_URI, {
                maxPoolSize: 10,
                minPoolSize: 2,
                serverSelectionTimeoutMS: 10000,
                socketTimeoutMS: 45000,
                heartbeatFrequencyMS: 10000
            });

            console.log("MongoDB Atlas connected successfully!");
            return;
        } catch (error) {
            console.error(
                `MongoDB connection attempt ${attempt}/${maxRetries} failed:`,
                error.message
            );

            if (attempt < maxRetries) {
                console.log("Retrying MongoDB connection in 3 seconds...");
                await new Promise(resolve => setTimeout(resolve, 3000));
            } else {
                throw error;
            }
        }
    }
};

// Connection monitoring
mongoose.connection.on("connected", () => {
    console.log("MongoDB connection established.");
});

mongoose.connection.on("disconnected", () => {
    console.warn("MongoDB disconnected. Mongoose will attempt to reconnect.");
});

mongoose.connection.on("reconnected", () => {
    console.log("MongoDB reconnected successfully.");
});

mongoose.connection.on("error", (error) => {
    console.error("MongoDB connection error:", error.message);
});

module.exports = connectDB;