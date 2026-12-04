import { useNavigate } from "react-router-dom";
import { ArrowLeft, BookOpen, Code2, ChevronRight } from "lucide-react";

export default function SubjectList() {
  const navigate = useNavigate();

  return (
    <div style={{
      minHeight: "100vh",
      background: "#f5f3ff",
      padding: "40px",
      color: "#1e1b4b",
      fontFamily: "Arial, sans-serif"
    }}>
      <button onClick={() => navigate("/home")} style={{
        background: "transparent",
        border: "none",
        color: "#6d28d9",
        cursor: "pointer",
        fontSize: "15px"
      }}>
        <ArrowLeft size={16} /> Back to Dashboard
      </button>

      <h1 style={{ fontSize: "32px", marginTop: "35px", color: "#1e1b4b" }}>
        Normal Practice
      </h1>

      <p style={{ color: "#64748b", fontSize: "16px" }}>
        Choose a subject to begin your preparation.
      </p>

      <div style={{
        background: "#ffffff",
        border: "1px solid #e2e8f0",
        borderRadius: "18px",
        padding: "28px",
        maxWidth: "360px",
        marginTop: "30px",
        boxShadow: "0 8px 25px rgba(30,27,75,0.07)"
      }}>
        <div style={{
          background: "#ede9fe",
          color: "#6d28d9",
          width: "55px",
          height: "55px",
          borderRadius: "14px",
          display: "flex",
          alignItems: "center",
          justifyContent: "center"
        }}>
          <Code2 size={28} />
        </div>

        <h2 style={{ color: "#1e1b4b", fontSize: "22px", marginTop: "20px" }}>
          Data Structures and Algorithms
        </h2>

        <p style={{ color: "#64748b", lineHeight: "1.6" }}>
          Learn DSA concepts and solve placement-level problems.
        </p>

        <p style={{ color: "#475569" }}>
          <BookOpen size={16} /> 15 Topics
        </p>

        <p style={{ color: "#475569" }}>10 pilot questions available</p>
        <p style={{ color: "#7c3aed", fontWeight: "bold" }}>
          Placement + Interview
        </p>

        <button
          onClick={() => navigate("/practice/DSA")}
          style={{
            width: "100%",
            padding: "13px",
            marginTop: "15px",
            background: "#6d28d9",
            color: "#ffffff",
            border: "none",
            borderRadius: "10px",
            fontSize: "15px",
            fontWeight: "bold",
            cursor: "pointer"
          }}
        >
          Explore Subject <ChevronRight size={16} />
        </button>
      </div>
    </div>
  );
}