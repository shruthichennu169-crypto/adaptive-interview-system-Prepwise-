const express = require("express");
const cors = require("cors");
const helmet = require("helmet");
const rateLimit = require("express-rate-limit");
const mongoose = require("mongoose");
const errorMiddleware = require("./middleware/errorMiddleware");
const authRoutes = require("./routes/authRoutes");
require("dotenv").config();

const app = express();
// Security headers
app.use(helmet());

// CORS
app.use(cors({
    origin: "http://localhost:5173"
}));
// Request body size limit
app.use(express.json({ limit: "10kb" }));

// API rate limiter
const apiLimiter = rateLimit({
    windowMs: 15 * 60 * 1000,
    limit: 100,
    standardHeaders: "draft-8",
    legacyHeaders: false,
    message: {
        message: "Too many requests. Please try again later."
    }
});

// Apply rate limit to API routes except health
app.use("/api", (req, res, next) => {
    if (req.path === "/health") {
        return next();
    }

    return apiLimiter(req, res, next);
});

// Root route
app.get("/", (req, res) => {
    res.json({
        message: "PrepWise Backend is running successfully!"
    });
});

// Health check
app.get("/api/health", (req, res) => {
    const databaseConnected = mongoose.connection.readyState === 1;

    res.status(databaseConnected ? 200 : 503).json({
        status: databaseConnected ? "OK" : "DEGRADED",
        backend: "Running",
        database: databaseConnected ? "Connected" : "Disconnected",
        project: "PrepWise",
        timestamp: new Date().toISOString()
    });
});
app.use("/api/auth", authRoutes);
// 404 handler
app.use((req, res, next) => {
    res.status(404).json({
        success: false,
        message: "Route not found"
    });
});
 // Centralized error handler
app.use(errorMiddleware);

module.exports = app;