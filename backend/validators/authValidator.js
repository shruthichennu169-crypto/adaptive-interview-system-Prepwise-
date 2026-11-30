const validateRegister = (req, res, next) => {
    const { name, email, password } = req.body;

    if (!name || !email || !password) {
        return res.status(400).json({
            success: false,
            message: "Name, email and password are required."
        });
    }

    if (typeof name !== "string" || name.trim().length < 2 || name.trim().length > 100) {
        return res.status(400).json({
            success: false,
            message: "Name must contain 2 to 100 characters."
        });
    }

    if (typeof email !== "string" || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.trim())) {
        return res.status(400).json({
            success: false,
            message: "Please provide a valid email address."
        });
    }

    if (typeof password !== "string" || password.length < 8 || password.length > 128) {
        return res.status(400).json({
            success: false,
            message: "Password must contain 8 to 128 characters."
        });
    }

    next();
};

const validateLogin = (req, res, next) => {
    const { email, password } = req.body;

    if (!email || !password) {
        return res.status(400).json({
            success: false,
            message: "Email/username and password are required."
        });
    }

    if (typeof password !== "string" || password.length > 128) {
        return res.status(400).json({
            success: false,
            message: "Invalid password format."
        });
    }

    next();
};

module.exports = {
    validateRegister,
    validateLogin
};