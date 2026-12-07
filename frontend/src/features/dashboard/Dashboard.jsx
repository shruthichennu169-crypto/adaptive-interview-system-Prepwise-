import { useAuth } from "../../context/AuthContext";
import { useState, useEffect, useRef } from "react";
import { useNavigate } from "react-router-dom";
import {
  Code2, Brain, MessageSquare, Users, Sparkles,
  Bell, ChevronRight, Search, TrendingUp, Star, Zap,
  User, FileText, BarChart2, LogOut, Menu, X,
} from "lucide-react";
import "./Dashboard.css";

const modules = [
  {
    title: "Normal Practice",
    description: "Solve curated coding problems across all difficulty levels at your own pace.",
    icon: Code2,
    gradient: "linear-gradient(135deg, #7c3aed, #6366f1)",
    shadow: "rgba(124,58,237,0.28)",
    tag: "Popular", meta: "500+ Problems", tagColor: "#7c3aed",
    route: "/practice/normal",
  },
  {
    title: "Adaptive Practice",
    description: "AI-powered sessions that adapt in real-time to your strengths and weaknesses.",
    icon: Brain,
    gradient: "linear-gradient(135deg, #0ea5e9, #38bdf8)",
    shadow: "rgba(14,165,233,0.28)",
    tag: "Smart", meta: "Dynamic", tagColor: "#0ea5e9",
    route: "/practice/adaptive",
  },
  {
    title: "AI Mock Interview",
    description: "Simulate real technical interviews with instant AI feedback and scoring.",
    icon: MessageSquare,
    gradient: "linear-gradient(135deg, #10b981, #34d399)",
    shadow: "rgba(16,185,129,0.28)",
    tag: "New", meta: "Unlimited", tagColor: "#059669",
    route: "/interview",
  },
  {
    title: "Peer Mock Interview",
    description: "Connect with peers for live mock interviews and collaborative learning.",
    icon: Users,
    gradient: "linear-gradient(135deg, #f59e0b, #fb923c)",
    shadow: "rgba(245,158,11,0.28)",
    tag: "Live", meta: "Real-time", tagColor: "#d97706",
    route: "/peer",
  },
  {
    title: "AI Assistant",
    description: "Your personal AI tutor for instant explanations, hints and guidance.",
    icon: Sparkles,
    gradient: "linear-gradient(135deg, #ec4899, #a855f7)",
    shadow: "rgba(236,72,153,0.28)",
    tag: "AI", meta: "24/7 Help", tagColor: "#db2777",
    route: "/assistant",
  },
];

const navLinks = ["Dashboard", "Practice", "Interviews", "Analytics", "Leaderboard", "Resources"];

export default function Dashboard() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const [activeNav, setActiveNav] = useState("Dashboard");
  const [menuOpen, setMenuOpen] = useState(false);
  const menuRef = useRef(null);

  useEffect(() => {
    const handleClickOutside = (e) => {
      if (menuRef.current && !menuRef.current.contains(e.target)) {
        setMenuOpen(false);
      }
    };
    if (menuOpen) document.addEventListener("mousedown", handleClickOutside);
    return () => document.removeEventListener("mousedown", handleClickOutside);
  }, [menuOpen]);

  const handleLogout = () => { logout(); navigate("/login"); };

  const firstName = user?.name?.split(" ")[0] || "Student";
  const avatarLetter = (user?.name || "S")[0].toUpperCase();

  const getGreeting = () => {
    const h = new Date().getHours();
    if (h < 12) return "Good Morning";
    if (h < 17) return "Good Afternoon";
    return "Good Evening";
  };

  return (
    <div className="dh-root">

      {/* ── HEADER ── */}
      <header className="dh-header">
        <div className="dh-header-inner">

          <div className="dh-logo">
            <div className="dh-logo-icon"><Zap size={16} /></div>
            <span>Prep<b>Wise</b></span>
          </div>

          <nav className="dh-nav">
            {navLinks.map((link) => (
              <button
                key={link}
                className={`dh-nav-link ${activeNav === link ? "active" : ""}`}
                onClick={() => setActiveNav(link)}
              >
                {link}
              </button>
            ))}
          </nav>

          <div className="dh-header-actions">
            <button className="dh-icon-btn"><Search size={16} /></button>
            <button className="dh-icon-btn dh-notif">
              <Bell size={16} />
              <span className="dh-notif-dot" />
            </button>
            <div className="dh-menu-wrap" ref={menuRef}>
              <button className="dh-menu-trigger" onClick={() => setMenuOpen(!menuOpen)}>
                <div className="dh-avatar">{avatarLetter}</div>
                <div className="dh-trigger-info">
                  <span className="dh-trigger-name">{firstName}</span>
                  <span className="dh-trigger-role">Student</span>
                </div>
                <div className="dh-trigger-chevron">{menuOpen ? <X size={14} /> : <Menu size={14} />}</div>
              </button>

              {menuOpen && (
                <div className="dh-dropdown">
                  <div className="dh-dropdown-header">
                    <div className="dh-dropdown-avatar">{avatarLetter}</div>
                    <div className="dh-dropdown-info">
                      <p className="dh-dropdown-name">{user?.name || "Student"}</p>
                      <p className="dh-dropdown-email">{user?.email || ""}</p>
                      <span className="dh-dropdown-badge">Student</span>
                    </div>
                  </div>
                  <div className="dh-dropdown-divider" />
                  <button className="dh-dropdown-item" onClick={() => { setMenuOpen(false); navigate("/profile"); }}>
                    <div className="dh-item-icon"><User size={14} /></div>
                    <div className="dh-item-text"><span>Profile</span><small>View your account</small></div>
                  </button>
                  <button className="dh-dropdown-item" onClick={() => { setMenuOpen(false); navigate("/interview"); }}>
                    <div className="dh-item-icon"><FileText size={14} /></div>
                    <div className="dh-item-text"><span>Upload Resume</span><small>AI-powered analysis</small></div>
                  </button>
                  <button className="dh-dropdown-item" onClick={() => { setMenuOpen(false); navigate("/analytics"); }}>
                    <div className="dh-item-icon"><BarChart2 size={14} /></div>
                    <div className="dh-item-text"><span>Your Performance</span><small>Track your progress</small></div>
                  </button>
                  <div className="dh-dropdown-divider" />
                  <button className="dh-dropdown-item signout" onClick={() => { setMenuOpen(false); handleLogout(); }}>
                    <div className="dh-item-icon signout-icon"><LogOut size={14} /></div>
                    <div className="dh-item-text"><span>Sign Out</span><small>See you next time</small></div>
                  </button>
                </div>
              )}
            </div>
          </div>

        </div>
      </header>
      <section className="dh-hero">
        <div className="dh-hero-panel">
          <div className="dh-hero-badge">
            <Star size={12} fill="#fff" color="#fff" />
            Interview Preparation Platform
          </div>
          <h1 className="dh-hero-title">
            {getGreeting()}, <span className="dh-hero-name">{firstName}</span> 👋
          </h1>
          <p className="dh-hero-sub">
            Track your progress, practice daily and build the skills that get you hired.
            You're one step closer to your dream job.
          </p>
          <div className="dh-hero-btns">
            <button className="dh-btn-primary" onClick={() => navigate("/practice")}>
              <Sparkles size={15} /> Start Practicing
            </button>
            <button className="dh-btn-ghost" onClick={() => navigate("/analytics")}>
              <TrendingUp size={15} /> View Progress
            </button>
          </div>
        </div>


      </section>

      {/* ── MODULES ── */}
      <main className="dh-main">
        <div className="dh-modules-panel">
          <div className="dh-section-head">
            <div>
              <h2 className="dh-section-title">Practice Modules</h2>
              <p className="dh-section-sub">Choose a module and start your preparation journey</p>
            </div>
            <button className="dh-view-all">View All <ChevronRight size={14} /></button>
          </div>

          <div className="dh-cards">
            {modules.map(({ title, description, icon: Icon, gradient, shadow, tag, meta, tagColor, route }) => (
              <div className="dh-card" key={title}>
                <div className="dh-card-head">
                  <div className="dh-card-icon" style={{ background: gradient, boxShadow: `0 6px 20px ${shadow}` }}>
                    <Icon size={22} color="white" />
                  </div>
                  <span className="dh-card-tag" style={{ color: tagColor, background: tagColor + "18" }}>
                    {tag}
                  </span>
                </div>
                <h3 className="dh-card-title">{title}</h3>
                <p className="dh-card-desc">{description}</p>
                <div className="dh-card-foot">
                  <span className="dh-card-meta" style={{ color: tagColor }}>{meta}</span>
                  <button
                    className="dh-card-btn"
                    style={{ background: gradient, boxShadow: `0 4px 14px ${shadow}` }}
                    onClick={() => navigate(route)}
                  >
                    Start <ChevronRight size={13} />
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      </main>

      {/* ── FOOTER ── */}
      <footer className="dh-footer">
        <div className="dh-footer-inner">
          <div className="dh-footer-brand">
            <div className="dh-logo">
              <div className="dh-logo-icon sm"><Zap size={13} /></div>
              <span style={{ fontSize: "14px" }}>Prep<b>Wise</b></span>
            </div>
            <p className="dh-footer-copy">© 2026 PrepWise. All rights reserved.</p>
          </div>
          <div className="dh-footer-links">
            {["Privacy Policy", "Terms of Service", "Help & Support", "Contact Us"].map((l) => (
              <a key={l} className="dh-footer-link">{l}</a>
            ))}
          </div>
          <span className="dh-live-badge">
            <span className="dh-live-dot" /> Live Platform
          </span>
        </div>
      </footer>

    </div>
  );
}
