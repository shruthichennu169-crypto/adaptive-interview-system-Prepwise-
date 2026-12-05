import { useState } from "react";
import { useNavigate } from "react-router-dom";
import * as pdfjsLib from "pdfjs-dist";
import mammoth from "mammoth";
import {
  FileText, Upload, Brain, LoaderCircle, CheckCircle,
  AlertCircle, Sparkles, Trash2, Code2, Globe, Database,
  Cloud, Wrench, Monitor, Cpu, Layers, ArrowLeft, Zap,
} from "lucide-react";
import interviewService from "../../services/interviewService";
import "./ResumeUpload.css";

pdfjsLib.GlobalWorkerOptions.workerSrc = new URL(
  "pdfjs-dist/build/pdf.worker.min.mjs",
  import.meta.url
).toString();

const categoryIcons = {
  "Programming Languages": Code2,
  "Web Development": Globe,
  "AI/ML": Brain,
  "Databases": Database,
  "Cloud Computing": Cloud,
  "Developer Tools": Wrench,
  "Operating Systems": Monitor,
  "Data Structures and Algorithms": Layers,
};

const categoryColors = {
  "Programming Languages": { bg: "#ede9fe", color: "#7c3aed", border: "#ddd6fe" },
  "Web Development":        { bg: "#e0f2fe", color: "#0284c7", border: "#bae6fd" },
  "AI/ML":                  { bg: "#fce7f3", color: "#db2777", border: "#fbcfe8" },
  "Databases":              { bg: "#dcfce7", color: "#16a34a", border: "#bbf7d0" },
  "Cloud Computing":        { bg: "#fff7ed", color: "#ea580c", border: "#fed7aa" },
  "Developer Tools":        { bg: "#f0fdf4", color: "#15803d", border: "#bbf7d0" },
  "Operating Systems":      { bg: "#fef9c3", color: "#a16207", border: "#fde68a" },
  "Data Structures and Algorithms": { bg: "#f1f5f9", color: "#475569", border: "#e2e8f0" },
};

export default function ResumeUpload() {
  const navigate = useNavigate();
  const [resumeText, setResumeText] = useState("");
  const [fileName, setFileName]     = useState("");
  const [result, setResult]         = useState(null);
  const [loading, setLoading]       = useState(false);
  const [error, setError]           = useState("");
  const [dragOver, setDragOver]     = useState(false);

  const processFile = async (file) => {
    if (!file) return;
    if (file.size > 10 * 1024 * 1024) { setError("File size must be less than 10 MB."); return; }

    const name = file.name.toLowerCase();
    const isPdf  = name.endsWith(".pdf")  || file.type === "application/pdf";
    const isDocx = name.endsWith(".docx") || file.type === "application/vnd.openxmlformats-officedocument.wordprocessingml.document";
    const isDoc  = name.endsWith(".doc")  || file.type === "application/msword";
    const isTxt  = name.endsWith(".txt")  || name.endsWith(".md") || file.type === "text/plain" || file.type === "text/markdown";

    if (!isPdf && !isDocx && !isDoc && !isTxt) {
      setError("Please upload a PDF, Word (.docx / .doc), or TXT file."); return;
    }
    if (isDoc) {
      setError(".doc format is not supported. Please save as .docx or copy-paste the text."); return;
    }

    setError(""); setResult(null);

    try {
      const arrayBuffer = await file.arrayBuffer();

      if (isPdf) {
        const pdf = await pdfjsLib.getDocument({ data: arrayBuffer }).promise;
        let text = "";
        for (let i = 1; i <= pdf.numPages; i++) {
          const page    = await pdf.getPage(i);
          const content = await page.getTextContent();
          text += content.items.map((s) => s.str).join(" ") + "\n";
        }
        if (!text.trim()) { setError("Could not extract text from this PDF. Try copy-pasting the content."); return; }
        setResumeText(text); setFileName(file.name);
      } else if (isDocx) {
        const { value } = await mammoth.extractRawText({ arrayBuffer });
        if (!value.trim()) { setError("Could not extract text from this Word document."); return; }
        setResumeText(value); setFileName(file.name);
      } else {
        const text = new TextDecoder().decode(arrayBuffer);
        setResumeText(text); setFileName(file.name);
      }
    } catch {
      setError("Unable to read this file. Please try another format or paste the text.");
    }
  };

  const handleDrop = (e) => {
    e.preventDefault(); setDragOver(false);
    processFile(e.dataTransfer.files?.[0]);
  };

  const handleExtract = async () => {
    if (!resumeText.trim()) { setError("Please upload a resume or paste your resume text."); return; }
    try {
      setLoading(true); setError(""); setResult(null);
      const data = await interviewService.extractResumeSkills(resumeText);
      if (data.status !== "success") throw new Error("Skill extraction was unsuccessful.");
      setResult(data);
    } catch (err) {
      setError(err.response?.data?.message || err.response?.data?.detail || err.message || "Unable to extract skills. Please try again.");
    } finally { setLoading(false); }
  };

  const handleClear = () => { setResumeText(""); setFileName(""); setResult(null); setError(""); };

  const renderSkill = (item, i) => (
    <div key={`${item.skill}-${i}`} className="ru-skill-row">
      <div className="ru-skill-left">
        <span className="ru-skill-name">{item.skill}</span>
        <div className="ru-progress-bg">
          <div className="ru-progress-fill" style={{ width: `${Math.min(100, Math.max(0, Number(item.confidence) || 0))}%` }} />
        </div>
      </div>
      <span className="ru-confidence">{Number(item.confidence).toFixed(1)}%</span>
    </div>
  );

  return (
    <div className="ru-root">
      {/* Header */}
      <header className="ru-header">
        <div className="ru-header-inner">
          <div className="ru-logo" onClick={() => navigate("/home")}>
            <div className="ru-logo-icon"><Zap size={15} /></div>
            <span>Prep<b>Wise</b></span>
          </div>
          <button className="ru-back-btn" onClick={() => navigate("/home")}>
            <ArrowLeft size={15} /> Back to Dashboard
          </button>
        </div>
      </header>

      <main className="ru-main">
        {/* Hero */}
        <div className="ru-hero">
          <div className="ru-hero-icon"><Brain size={28} /></div>
          <h1 className="ru-hero-title">AI Resume Skill Extractor</h1>
          <p className="ru-hero-sub">
            Upload your resume and let PrepWise's trained DistilBERT model identify
            and categorize your technical skills instantly.
          </p>
          <div className="ru-hero-badges">
            <span className="ru-badge"><Cpu size={11} /> DistilBERT Model</span>
            <span className="ru-badge"><Sparkles size={11} /> AI-Powered</span>
            <span className="ru-badge"><FileText size={11} /> PDF · DOCX · TXT</span>
          </div>
        </div>

        {/* Upload Card */}
        <div className="ru-card">
          <div className="ru-card-section-label">
            <Upload size={14} /> Upload Resume
          </div>

          {/* Drop Zone */}
          <div
            className={`ru-dropzone${dragOver ? " ru-dropzone--over" : ""}${fileName ? " ru-dropzone--filled" : ""}`}
            onDragOver={(e) => { e.preventDefault(); setDragOver(true); }}
            onDragLeave={() => setDragOver(false)}
            onDrop={handleDrop}
          >
            {fileName ? (
              <div className="ru-file-info">
                <div className="ru-file-icon"><FileText size={22} /></div>
                <div>
                  <p className="ru-file-name">{fileName}</p>
                  <p className="ru-file-hint">File loaded successfully</p>
                </div>
                <button className="ru-file-remove" onClick={handleClear}><Trash2 size={14} /></button>
              </div>
            ) : (
              <>
                <div className="ru-drop-icon"><Upload size={26} /></div>
                <p className="ru-drop-title">Drag & drop your resume here</p>
                <p className="ru-drop-sub">PDF · Word (.docx) · TXT · Max 10 MB</p>
                <label className="ru-browse-btn">
                  Browse File
                  <input type="file" accept=".pdf,.docx,.txt,.md,application/pdf,application/vnd.openxmlformats-officedocument.wordprocessingml.document,text/plain" onChange={(e) => processFile(e.target.files?.[0])} hidden />
                </label>
              </>
            )}
          </div>

          {/* Divider */}
          <div className="ru-divider"><span /><p>OR PASTE RESUME TEXT</p><span /></div>

          {/* Textarea */}
          <textarea
            className="ru-textarea"
            value={resumeText}
            onChange={(e) => { setResumeText(e.target.value); setResult(null); setError(""); }}
            placeholder="Paste your resume content here..."
            rows={10}
            maxLength={100000}
          />
          <p className="ru-char-count">{resumeText.length.toLocaleString()} / 100,000 characters</p>

          {/* Error */}
          {error && (
            <div className="ru-error">
              <AlertCircle size={16} /> {error}
            </div>
          )}

          {/* Actions */}
          <div className="ru-actions">
            <button className="ru-btn-clear" onClick={handleClear} disabled={loading}>
              <Trash2 size={15} /> Clear
            </button>
            <button className="ru-btn-extract" onClick={handleExtract} disabled={loading || !resumeText.trim()}>
              {loading ? <><LoaderCircle size={16} className="ru-spin" /> Analyzing...</> : <><Sparkles size={16} /> Extract Skills</>}
            </button>
          </div>
        </div>

        {/* Results */}
        {result && (
          <div className="ru-result-card">
            {/* Result Header */}
            <div className="ru-result-header">
              <div className="ru-result-header-left">
                <div className="ru-result-check"><CheckCircle size={20} /></div>
                <div>
                  <h2 className="ru-result-title">Skill Extraction Complete</h2>
                  <p className="ru-result-sub">DistilBERT successfully analyzed your resume</p>
                </div>
              </div>
            </div>

            {/* Stats */}
            <div className="ru-stats">
              <div className="ru-stat">
                <span className="ru-stat-num">{result.skill_count ?? result.skills?.length ?? 0}</span>
                <span className="ru-stat-label">Skills Identified</span>
              </div>
              <div className="ru-stat">
                <span className="ru-stat-num">{result.categorized_skills?.length ?? 0}</span>
                <span className="ru-stat-label">Categories Found</span>
              </div>
              <div className="ru-stat">
                <span className="ru-stat-num">DistilBERT</span>
                <span className="ru-stat-label">Extraction Model</span>
              </div>
            </div>

            {/* Categories */}
            <h3 className="ru-section-title">Skills by Category</h3>

            {result.categorized_skills?.length > 0 ? (
              <div className="ru-category-grid">
                {result.categorized_skills.map((cat, ci) => {
                  const Icon   = categoryIcons[cat.category] || Cpu;
                  const colors = categoryColors[cat.category] || { bg: "#f1f5f9", color: "#475569", border: "#e2e8f0" };
                  return (
                    <div key={`${cat.category}-${ci}`} className="ru-cat-card" style={{ borderColor: colors.border }}>
                      <div className="ru-cat-header">
                        <div className="ru-cat-icon" style={{ background: colors.bg, color: colors.color }}>
                          <Icon size={17} />
                        </div>
                        <h4 className="ru-cat-title" style={{ color: colors.color }}>{cat.category}</h4>
                      </div>
                      {cat.subcategories?.map((sub, si) => (
                        <div key={`${sub.subcategory}-${si}`} className="ru-subcat">
                          <p className="ru-subcat-title">{sub.subcategory}</p>
                          <div className="ru-skill-list">{sub.skills?.map(renderSkill)}</div>
                        </div>
                      ))}
                    </div>
                  );
                })}
              </div>
            ) : (
              <p className="ru-empty">No categorized technical skills were found.</p>
            )}

            {/* All Skills Accordion */}
            <details className="ru-all-skills">
              <summary className="ru-all-skills-summary">
                <Layers size={14} /> View all extracted skills ({result.skills?.length ?? 0})
              </summary>
              <div className="ru-skill-list ru-all-skill-list">{result.skills?.map(renderSkill)}</div>
            </details>
          </div>
        )}
      </main>
    </div>
  );
}
