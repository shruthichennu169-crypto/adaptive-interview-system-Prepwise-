
const bcrypt = require("bcryptjs");
const jwt = require("jsonwebtoken");
const { OAuth2Client } = require("google-auth-library");
const User = require("../models/User");

const googleClient = new OAuth2Client(process.env.GOOGLE_CLIENT_ID);

const createToken = (user) => {
    return jwt.sign(
        { userId: user._id },
        process.env.JWT_SECRET,
        { expiresIn: "1d" }
    );
};

const formatUser = (user) => ({
    id: user._id,
    name: user.name,
    email: user.email,
    role: user.role
});

const registerUser = async ({ name, email, password }) => {
    const normalizedEmail = email.toLowerCase().trim();

    const existingUser = await User.findOne({ email: normalizedEmail });

    if (existingUser) {
        const error = new Error("Email is already registered.");
        error.statusCode = 409;
        throw error;
    }

    const hashedPassword = await bcrypt.hash(password, 12);

    const user = await User.create({
        name: name.trim(),
        email: normalizedEmail,
        password: hashedPassword
    });

    return formatUser(user);
};

const loginUser = async ({ email, password }) => {
    const normalizedEmail = email.toLowerCase().trim();

    const user = await User.findOne({
        $or: [
            { email: normalizedEmail },
            { name: normalizedEmail }
        ]
    });

    if (!user || !user.password) {
        const error = new Error("Invalid email or password.");
        error.statusCode = 401;
        throw error;
    }

    if (!user.isActive) {
        const error = new Error("Account is inactive.");
        error.statusCode = 403;
        throw error;
    }

    const passwordMatch = await bcrypt.compare(password, user.password);

    if (!passwordMatch) {
        const error = new Error("Invalid email or password.");
        error.statusCode = 401;
        throw error;
    }

    return {
        token: createToken(user),
        user: formatUser(user)
    };
};

const loginWithGoogle = async (credential) => {
    if (!process.env.GOOGLE_CLIENT_ID) {
        const error = new Error("Google authentication is not configured.");
        error.statusCode = 500;
        throw error;
    }

    const ticket = await googleClient.verifyIdToken({
        idToken: credential,
        audience: process.env.GOOGLE_CLIENT_ID
    });

    const payload = ticket.getPayload();

    if (!payload || !payload.email || !payload.email_verified) {
        const error = new Error("Google account email is not verified.");
        error.statusCode = 401;
        throw error;
    }

    const normalizedEmail = payload.email.toLowerCase().trim();

    let user = await User.findOne({ email: normalizedEmail });

    if (user) {
        if (!user.isActive) {
            const error = new Error("Account is inactive.");
            error.statusCode = 403;
            throw error;
        }

        if (user.googleId && user.googleId !== payload.sub) {
            const error = new Error("This email is linked to a different Google account.");
            error.statusCode = 409;
            throw error;
        }

        if (!user.googleId) {
            user.googleId = payload.sub;
            await user.save();
        }
    } else {
        user = await User.create({
            name: payload.name || normalizedEmail.split("@")[0],
            email: normalizedEmail,
            googleId: payload.sub,
            password: null
        });
    }

    return {
        token: createToken(user),
        user: formatUser(user)
    };
};

module.exports = {
    registerUser,
    loginUser,
    loginWithGoogle
};
