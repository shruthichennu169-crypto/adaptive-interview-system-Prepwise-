const app = require("./app");
const connectDB = require("./config/database");
const mongoose = require("mongoose");

const PORT = process.env.PORT || 5000;

let server;

const startServer = async () => {
    try {
        await connectDB();

        server = app.listen(PORT, () => {
            console.log(`PrepWise backend running on http://localhost:${PORT}`);
        });

        server.on("error", (error) => {
            console.error("Server error:", error.message);
        });

    } catch (error) {
        console.error("Backend startup failed:", error.message);
        process.exit(1);
    }
};

// Graceful shutdown
const shutdown = async (signal) => {
    console.log(`${signal} received. Shutting down gracefully...`);

    if (server) {
        server.close(async () => {
            try {
                await mongoose.connection.close();
                console.log("MongoDB connection closed.");
                console.log("Backend shutdown complete.");
                process.exit(0);
            } catch (error) {
                console.error("Shutdown error:", error.message);
                process.exit(1);
            }
        });
    } else {
        await mongoose.connection.close();
        process.exit(0);
    }
};

process.on("SIGINT", () => shutdown("SIGINT"));
process.on("SIGTERM", () => shutdown("SIGTERM"));

process.on("unhandledRejection", (error) => {
    console.error("Unhandled rejection:", error.message);
    shutdown("UNHANDLED_REJECTION");
});

startServer();