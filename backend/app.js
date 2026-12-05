
const express = require("express");
const cors = require("cors");
const helmet = require("helmet");
const rateLimit = require("express-rate-limit");
const mongoose = require("mongoose");
require("dotenv").config();

// Middleware
const errorMiddleware = require("./middleware/errorMiddleware");

// Routes
const authRoutes = require("./routes/authRoutes");
const skillRoutes = require("./routes/skillRoutes");
const submissionRoutes = require("./routes/submissionRoutes");

const app = express();

// ========================================
// SECURITY HEADERS
// ========================================
app.use(helmet());

// ========================================
// CORS CONFIGURATION
// ========================================
app.use(
    cors({
        origin: "http://localhost:5173",
        credentials: true
    })
);

// ========================================
// REQUEST BODY PARSER
// ========================================
app.use(express.json({ limit: "1mb" }));

// ========================================
// API RATE LIMITER
// ========================================
const apiLimiter = rateLimit({
    windowMs: 15 * 60 * 1000,
    limit: 100,
    standardHeaders: "draft-8",
    legacyHeaders: false,
    message: {
        success: false,
        message: "Too many requests. Please try again later."
    }
});

// Apply rate limiting to API routes except health check
app.use("/api", (req, res, next) => {
    if (req.path === "/health") {
        return next();
    }

    return apiLimiter(req, res, next);
});

// ========================================
// ROOT ROUTE
// ========================================
app.get("/", (req, res) => {
    res.status(200).json({
        success: true,
        message: "PrepWise Backend is running successfully!"
    });
});

// ========================================
// HEALTH CHECK
// ========================================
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

// ========================================
// AUTHENTICATION ROUTES
// ========================================
app.use("/api/auth", authRoutes);

// ========================================
// SKILL EXTRACTION ROUTES
// ========================================
app.use("/api/skills", skillRoutes);

// ========================================
// PROBLEM SUBMISSION ROUTES
// ========================================
app.use("/api/submissions", submissionRoutes);

// ========================================
// 404 - ROUTE NOT FOUND
// ========================================
app.use((req, res, next) => {
    res.status(404).json({
        success: false,
        message: "Route not found"
    });
});

// ========================================
// CENTRALIZED ERROR HANDLER
// ========================================
app.use(errorMiddleware);

// ========================================
// EXPORT APPLICATION
// ========================================
module.exports = app;
