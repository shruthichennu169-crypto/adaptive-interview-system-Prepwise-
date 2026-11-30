require("dotenv").config();
const mongoose = require("mongoose");
const bcrypt = require("bcryptjs");

async function resetPassword() {
    try {
        await mongoose.connect(process.env.MONGODB_URI);

        const newPassword = "EnterYourNewPassword123";

        const hashedPassword = await bcrypt.hash(newPassword, 12);

        const result = await mongoose.connection.collection("users").updateOne(
            { email: "prepwise.test123@gmail.com" },
            { $set: { password: hashedPassword } }
        );

        if (result.matchedCount === 1) {
            console.log("Existing account password updated successfully!");
        } else {
            console.log("Account not found.");
        }
    } catch (error) {
        console.error("Error:", error.message);
    } finally {
        await mongoose.disconnect();
    }
}

resetPassword();