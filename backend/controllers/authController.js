const authService = require("../services/authService");

const register = async (req, res, next) => {
    try {
        const user = await authService.registerUser(req.body);

        res.status(201).json({
            success: true,
            message: "User registered successfully.",
            user
        });
    } catch (error) {
        next(error);
    }
};

const login = async (req, res, next) => {
    try {
        const result = await authService.loginUser(req.body);

        res.status(200).json({
            success: true,
            message: "Login successful.",
            ...result
        });
    } catch (error) {
        next(error);
    }
};

const googleLogin = async (req, res, next) => {
    try {
        const { access_token, profile } = req.body;

        if (!profile || !profile.email) {
            return res.status(400).json({ success: false, message: "Google profile is required." });
        }

        const normalizedEmail = profile.email.toLowerCase().trim();
        let user = await require("../models/User");
        user = await user.findOne({ email: normalizedEmail });

        const User = require("../models/User");
        const bcrypt = require("bcryptjs");
        const jwt = require("jsonwebtoken");

        let existingUser = await User.findOne({ email: normalizedEmail });

        if (!existingUser) {
            existingUser = await User.create({
                name: profile.name || normalizedEmail.split("@")[0],
                email: normalizedEmail,
                googleId: profile.sub || profile.email,
                password: null,
                isActive: true
            });
        }

        const token = jwt.sign(
            { userId: existingUser._id },
            process.env.JWT_SECRET,
            { expiresIn: "1d" }
        );

        res.status(200).json({
            success: true,
            message: "Google login successful.",
            token,
            user: {
                id: existingUser._id,
                name: existingUser.name,
                email: existingUser.email,
                role: existingUser.role
            }
        });
    } catch (error) {
        next(error);
    }
};

module.exports = {
    register,
    login,
    googleLogin
};