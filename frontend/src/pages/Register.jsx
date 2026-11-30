import { useState } from "react";
import { Mail, Lock, Eye, EyeOff, User, ArrowRight, Sparkles } from "lucide-react";
import "./Login.css";

export default function Register() {
  const [formError, setFormError] = useState("");
  const [fieldErrors, setFieldErrors] = useState({});
  const [loading, setLoading] = useState(false);
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setFormError("");

    const errors = {};
    if (!name.trim()) errors.name = "Name is required.";
    if (!email.trim()) errors.email = "Email is required.";
    if (!password) errors.password = "Password is required.";
    else if (password.length < 8) errors.password = "Minimum 8 characters.";

    if (Object.keys(errors).length > 0) {
      setFieldErrors(errors);
      return;
    }

    setFieldErrors({});
    setLoading(true);

    try {
      // Step 1: Register
      const registerRes = await fetch("/api/auth/register", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: name.trim(), email: email.trim().toLowerCase(), password }),
      });
      const registerData = await registerRes.json();
      if (!registerRes.ok) {
        setFormError(registerData.message || "Registration failed.");
        setLoading(false);
        return;
      }

      // Step 2: Auto login
      const loginRes = await fetch("/api/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email: email.trim().toLowerCase(), password }),
      });
      const loginData = await loginRes.json();
      if (!loginRes.ok) {
        setFormError("Registered! Please sign in.");
        setLoading(false);
        window.location.href = "/login";
        return;
      }

      // Step 3: Save token and go to home
      localStorage.setItem("prepwise_token", loginData.token);
      localStorage.setItem("prepwise_user", JSON.stringify(loginData.user));
      window.location.href = "/home";

    } catch (err) {
      setFormError("Network error. Make sure the server is running.");
      setLoading(false);
    }
  };

  return (
    <main className="login-page">
      <div className="ambient ambient-one"></div>
      <div className="ambient ambient-two"></div>

      <section className="login-shell" style={{ gridTemplateColumns: "1fr", maxWidth: "480px", minHeight: "auto" }}>
        <section className="form-panel">

          <div className="form-top">
            <span>STUDENT PORTAL</span>
            <div className="secure-label"><span>●</span> Secure Sign Up</div>
          </div>

          <div className="form-content">
            <div className="form-heading">
              <div className="welcome-icon"><Sparkles size={19} /></div>
              <h2>Create Account</h2>
              <p>Join PrepWise and start your preparation journey.</p>
            </div>

            <form onSubmit={handleSubmit}>
              {formError && (
                <div className="login-error" role="alert">{formError}</div>
              )}

              <div className="input-group">
                <label>Full Name</label>
                <div className={`input-wrapper ${fieldErrors.name ? "input-error" : ""}`}>
                  <span className="input-icon"><User /></span>
                  <input
                    type="text"
                    placeholder="Enter your full name"
                    value={name}
                    onChange={(e) => { setName(e.target.value); setFieldErrors(p => ({ ...p, name: "" })); }}
                  />
                </div>
                {fieldErrors.name && <p className="field-error">{fieldErrors.name}</p>}
              </div>

              <div className="input-group">
                <label>Email Address</label>
                <div className={`input-wrapper ${fieldErrors.email ? "input-error" : ""}`}>
                  <span className="input-icon"><Mail /></span>
                  <input
                    type="text"
                    placeholder="Enter your email address"
                    value={email}
                    onChange={(e) => { setEmail(e.target.value); setFieldErrors(p => ({ ...p, email: "" })); }}
                  />
                </div>
                {fieldErrors.email && <p className="field-error">{fieldErrors.email}</p>}
              </div>

              <div className="input-group">
                <label>Password</label>
                <div className={`input-wrapper ${fieldErrors.password ? "input-error" : ""}`}>
                  <span className="input-icon"><Lock /></span>
                  <input
                    type={showPassword ? "text" : "password"}
                    placeholder="Minimum 8 characters"
                    value={password}
                    onChange={(e) => { setPassword(e.target.value); setFieldErrors(p => ({ ...p, password: "" })); }}
                  />
                  <button type="button" className="password-toggle" onClick={() => setShowPassword(!showPassword)}>
                    {showPassword ? <EyeOff size={17} /> : <Eye size={17} />}
                  </button>
                </div>
                {fieldErrors.password && <p className="field-error">{fieldErrors.password}</p>}
              </div>

              <button type="submit" className="login-button" disabled={loading}>
                {loading ? "Creating Account..." : "Create Account"}
                {!loading && <ArrowRight size={17} />}
              </button>

              <p className="signup-text">
                Already have an account? <a href="/login">Sign In</a>
              </p>
            </form>
          </div>
        </section>
      </section>
    </main>
  );
}
