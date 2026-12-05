
import { useNavigate, useParams } from "react-router-dom";
import { ArrowLeft, ChevronRight } from "lucide-react";

const topics = [
  { name: "Arrays", id: "arrays" },
  { name: "Strings", id: "strings" },
  { name: "Searching", id: "searching" },
  { name: "Sorting", id: "sorting" },
  { name: "Linked Lists", id: "linked-lists" },
  { name: "Stack", id: "stacks" },
  { name: "Queue", id: "queues" },
  { name: "Recursion", id: "recursion" },
  { name: "Hashing", id: "hashing" },
  { name: "Trees", id: "trees" },
  { name: "Binary Search Trees", id: "bst" },
  { name: "Heaps", id: "heaps" },
  { name: "Graphs", id: "graphs" },
  { name: "Greedy Algorithms", id: "greedy" },
  { name: "Dynamic Programming", id: "dynamic-programming" }
];

export default function TopicRoadmap() {
  const navigate = useNavigate();
  const { subjectId } = useParams();

  return (
    <div style={{
      minHeight: "100vh",
      background: "#f5f3ff",
      padding: "40px",
      fontFamily: "Arial, sans-serif",
      color: "#1e1b4b"
    }}>
      <button
        onClick={() => navigate("/practice")}
        style={{
          border: "none",
          background: "transparent",
          color: "#6d28d9",
          cursor: "pointer",
          display: "flex",
          alignItems: "center",
          gap: "6px"
        }}
      >
        <ArrowLeft size={16} />
        Back to Subjects
      </button>

      <h1>{subjectId.toUpperCase()} – Learning Roadmap</h1>

      <p style={{ color: "#64748b" }}>
        Follow the topics from fundamentals to advanced concepts.
      </p>

      <div style={{
        display: "grid",
        gap: "14px",
        maxWidth: "750px"
      }}>
        {topics.map((topic, index) => (
          <div
            key={topic.id}
            onClick={() =>
              navigate(`/practice/${subjectId}/${topic.id}`)
            }
            role="button"
            tabIndex={0}
            onKeyDown={e => {
              if (e.key === "Enter" || e.key === " ") {
                e.preventDefault();
                navigate(`/practice/${subjectId}/${topic.id}`);
              }
            }}
            style={{
              background: "#ffffff",
              padding: "20px",
              borderRadius: "12px",
              border: "1px solid #e2e8f0",
              display: "flex",
              alignItems: "center",
              gap: "15px",
              cursor: "pointer"
            }}
          >
            <strong style={{
              background: "#ede9fe",
              color: "#6d28d9",
              padding: "10px 14px",
              borderRadius: "9px"
            }}>
              {String(index + 1).padStart(2, "0")}
            </strong>

            <div>
              <h3 style={{ margin: 0 }}>{topic.name}</h3>
              <p style={{ color: "#64748b", marginBottom: 0 }}>
                Easy · Medium · Hard
              </p>
            </div>

            <ChevronRight
              color="#7c3aed"
              style={{ marginLeft: "auto" }}
            />
          </div>
        ))}
      </div>
    </div>
  );
}
