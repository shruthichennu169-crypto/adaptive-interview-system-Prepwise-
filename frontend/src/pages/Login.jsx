import { useState } from "react";
import { useGoogleLogin } from "@react-oauth/google";
import { Code2, Brain, Target, Mail, Lock, Eye, EyeOff, ArrowRight, Sparkles, User } from "lucide-react";
import "./Login.css";

export default function Login() {
  const [tab, setTab] = useState("signin");
  const [formError, setFormError] = useState("");
  const [fieldErrors, setFieldErrors] = useState({});
  const [loading, setLoading] = useState(false);

  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);

  const switchTab = (t) => {
    setTab(t);
    setFormError("");
    setFieldErrors({});
    setName(""); setEmail(""); setPassword("");
  };

  const handleGoogleLogin = useGoogleLogin({
    onSuccess: async (tokenResponse) => {
      try {
        const userInfoRes = await fetch("https://www.googleapis.com/oauth2/v3/userinfo", {
          headers: { Authorization: `Bearer ${tokenResponse.access_token}` },
        });
        const profile = await userInfoRes.json();
        const res = await fetch("/api/auth/google", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ access_token: tokenResponse.access_token, profile }),
        });
        const data = await res.json();
        if (!res.ok) throw new Error(data.message);
        localStorage.setItem("prepwise_token", data.token);
        localStorage.setItem("prepwise_user", JSON.stringify(data.user));
        window.location.href = "/home";
      } catch {
        setFormError("Google sign in failed. Please try again.");
      }
    },
    onError: () => setFormError("Google sign in failed. Please try again."),
  });

  const handleSignIn = async (e) => {
    e.preventDefault();
    setFormError("");
    const errors = {};
    if (!email.trim()) errors.email = "Email is required.";
    if (!password) errors.password = "Password is required.";
    if (Object.keys(errors).length > 0) { setFieldErrors(errors); return; }
    setFieldErrors({});
    setLoading(true);
    try {
      const res = await fetch("/api/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email: email.trim().toLowerCase(), password }),
      });
      const data = await res.json();
      if (!res.ok) {
        setFormError("Incorrect email or password. Please try again.");
        setLoading(false);
        return;
      }
      localStorage.setItem("prepwise_token", data.token);
      localStorage.setItem("prepwise_user", JSON.stringify(data.user));
      window.location.href = "/home";
    } catch {
      setFormError("Network error. Make sure the server is running.");
      setLoading(false);
    }
  };

  const handleSignUp = async (e) => {
    e.preventDefault();
    setFormError("");
    const errors = {};
    if (!name.trim()) errors.name = "Name is required.";
    if (!email.trim()) errors.email = "Email is required.";
    if (!password) errors.password = "Password is required.";
    else if (password.length < 8) errors.password = "Minimum 8 characters.";
    if (Object.keys(errors).length > 0) { setFieldErrors(errors); return; }
    setFieldErrors({});
    setLoading(true);
    try {
      const res = await fetch("/api/auth/register", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: name.trim(), email: email.trim().toLowerCase(), password }),
      });
      const data = await res.json();
      if (!res.ok) {
        setFormError(data.message || "Registration failed.");
        setLoading(false);
        return;
      }
      // Auto login after signup
      const loginRes = await fetch("/api/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email: email.trim().toLowerCase(), password }),
      });
      const loginData = await loginRes.json();
      localStorage.setItem("prepwise_token", loginData.token);
      localStorage.setItem("prepwise_user", JSON.stringify(loginData.user));
      window.location.href = "/home";
    } catch {
      setFormError("Network error. Make sure the server is running.");
      setLoading(false);
    }
  };

  return (
    <main className="login-page">
      <div className="ambient ambient-one"></div>
      <div className="ambient ambient-two"></div>

      <section className="login-shell">

        {/* LEFT BRAND PANEL */}
        <aside className="brand-panel">
          <div className="brand-top">
            <div className="brand-logo"><span className="logo-symbol">P</span></div>
            <div>
              <h2>Prep<span>Wise</span></h2>
              <p>SMARTER PRACTICE. BETTER PREPARATION.</p>
            </div>
          </div>

          <div className="brand-content">
            <div className="eyebrow"><span className="live-dot"></span>YOUR INTERVIEW JOURNEY STARTS HERE</div>
            <h1>Prepare Smarter.<br />Perform <span>Better.</span></h1>
            <p className="brand-description">Build your confidence with personalized interview preparation. Practice coding, strengthen your technical skills and get ready for your dream career.</p>

            <div className="feature-list">
              <div className="feature-item">
                <div className="feature-icon purple-icon"><Code2 size={20} /></div>
                <div><h4>Smart Coding Practice</h4><p>Practice problems from basic to advanced levels.</p></div>
              </div>
              <div className="feature-item">
                <div className="feature-icon teal-icon"><Brain size={20} /></div>
                <div><h4>Adaptive Learning</h4><p>Practice based on your skills and progress.</p></div>
              </div>
              <div className="feature-item">
                <div className="feature-icon orange-icon"><Target size={20} /></div>
                <div><h4>Interview Preparation</h4><p>Improve your confidence for technical interviews.</p></div>
              </div>
            </div>
          </div>

          <div className="visual-area">
            <div className="orbit orbit-one"></div>
            <div className="orbit orbit-two"></div>
            <div className="center-orb"><span className="orb-inner">&lt;/&gt;</span></div>
            <div className="floating-card card-code">
              <span className="mini-dot"></span><span className="mini-dot"></span><span className="mini-dot"></span>
              <div className="code-lines"><i></i><i></i><i></i><i></i></div>
            </div>
            <div className="floating-card card-progress">
              <div className="progress-top"><span>YOUR PROGRESS</span><strong>82%</strong></div>
              <div className="progress-track"><div></div></div>
              <small>Keep learning. Keep growing.</small>
            </div>
            <Sparkles className="spark spark-one" size={17} />
            <Sparkles className="spark spark-two" />
            <Sparkles className="spark spark-three" size={13} />
          </div>

          <div className="brand-footer">
            <span>© 2026 PrepWise</span>
            <span>Learn · Practice · Succeed</span>
          </div>
        </aside>

        {/* RIGHT FORM PANEL */}
        <section className="form-panel">
          <div className="form-top">
            <span>STUDENT PORTAL</span>
            <div className="secure-label"><span>●</span> Secure Login</div>
          </div>

          <div className="form-content">
            <div className="mobile-logo">
              <div className="brand-logo"><span className="logo-symbol">P</span></div>
              <h2>Prep<span>Wise</span></h2>
            </div>

            <div className="auth-tabs">
              <button className={`auth-tab${tab === "signin" ? " active" : ""}`} onClick={() => switchTab("signin")}>Sign In</button>
              <button className={`auth-tab${tab === "signup" ? " active" : ""}`} onClick={() => switchTab("signup")}>Sign Up</button>
            </div>

            {/* SIGN IN FORM */}
            {tab === "signin" && (
              <form onSubmit={handleSignIn}>
                {formError && <div className="login-error" role="alert">{formError}</div>}

                <div className="input-group">
                  <label>Email Address</label>
                  <div className={`input-wrapper ${fieldErrors.email ? "input-error" : ""}`}>
                    <span className="input-icon"><Mail /></span>
                    <input type="text" placeholder="Enter your email" value={email}
                      onChange={(e) => { setEmail(e.target.value); setFieldErrors(p => ({ ...p, email: "" })); }} />
                  </div>
                  {fieldErrors.email && <p className="field-error">{fieldErrors.email}</p>}
                </div>

                <div className="input-group">
                  <div className="password-label">
                    <label>Password</label>
                    <a href="/forgot-password">Forgot Password?</a>
                  </div>
                  <div className={`input-wrapper ${fieldErrors.password ? "input-error" : ""}`}>
                    <span className="input-icon"><Lock /></span>
                    <input type={showPassword ? "text" : "password"} placeholder="Enter your password" value={password}
                      onChange={(e) => { setPassword(e.target.value); setFieldErrors(p => ({ ...p, password: "" })); }} />
                    <button type="button" className="password-toggle" onClick={() => setShowPassword(!showPassword)}>
                      {showPassword ? <EyeOff size={17} /> : <Eye size={17} />}
                    </button>
                  </div>
                  {fieldErrors.password && <p className="field-error">{fieldErrors.password}</p>}
                </div>

                <button type="submit" className="login-button" disabled={loading}>
                  {loading ? "Signing in..." : "Sign In"}
                  {!loading && <ArrowRight size={17} />}
                </button>

                <div className="divider"><span></span><p>OR CONTINUE WITH</p><span></span></div>
                <div className="social-buttons">
                  <button type="button" className="social-button" onClick={() => handleGoogleLogin()}>
                    <span className="google-letter">G</span> Google
                  </button>
                  <button type="button" className="social-button" onClick={() => switchTab("signup")}>
                    <span>✦</span> Sign Up
                  </button>
                </div>

                <p className="signup-text">Don't have an account? <a onClick={() => switchTab("signup")} style={{ cursor: "pointer" }}>Sign Up</a></p>
              </form>
            )}

            {/* SIGN UP FORM */}
            {tab === "signup" && (
              <form onSubmit={handleSignUp}>
                {formError && <div className="login-error" role="alert">{formError}</div>}

                <div className="input-group">
                  <label>Full Name</label>
                  <div className={`input-wrapper ${fieldErrors.name ? "input-error" : ""}`}>
                    <span className="input-icon"><User /></span>
                    <input type="text" placeholder="Enter your full name" value={name}
                      onChange={(e) => { setName(e.target.value); setFieldErrors(p => ({ ...p, name: "" })); }} />
                  </div>
                  {fieldErrors.name && <p className="field-error">{fieldErrors.name}</p>}
                </div>

                <div className="input-group">
                  <label>Email Address</label>
                  <div className={`input-wrapper ${fieldErrors.email ? "input-error" : ""}`}>
                    <span className="input-icon"><Mail /></span>
                    <input type="text" placeholder="Enter your email" value={email}
                      onChange={(e) => { setEmail(e.target.value); setFieldErrors(p => ({ ...p, email: "" })); }} />
                  </div>
                  {fieldErrors.email && <p className="field-error">{fieldErrors.email}</p>}
                </div>

                <div className="input-group">
                  <label>Password</label>
                  <div className={`input-wrapper ${fieldErrors.password ? "input-error" : ""}`}>
                    <span className="input-icon"><Lock /></span>
                    <input type={showPassword ? "text" : "password"} placeholder="Minimum 8 characters" value={password}
                      onChange={(e) => { setPassword(e.target.value); setFieldErrors(p => ({ ...p, password: "" })); }} />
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

                <div className="divider"><span></span><p>OR CONTINUE WITH</p><span></span></div>
                <div className="social-buttons">
                  <button type="button" className="social-button" onClick={() => handleGoogleLogin()}>
                    <span className="google-letter">G</span> Google
                  </button>
                  <button type="button" className="social-button" onClick={() => switchTab("signin")}>
                    <span>→</span> Sign In
                  </button>
                </div>

                <p className="signup-text">Already have an account? <a onClick={() => switchTab("signin")} style={{ cursor: "pointer" }}>Sign In</a></p>
              </form>
            )}
          </div>

          <div className="form-bottom">
            <span>Privacy Policy</span>
            <span>Terms of Service</span>
            <span>Help & Support</span>
          </div>
        </section>
      </section>
    </main>
  );
}
