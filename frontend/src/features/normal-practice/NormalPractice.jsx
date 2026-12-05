import { useState } from "react";
import { useNavigate } from "react-router-dom";
import {
  Zap, ArrowLeft, Code2, Database, Globe, Cpu, GitBranch,
  Binary, Search, ChevronRight, BookOpen, CheckCircle,
  Circle, Lock, Clock, BarChart2, X, Play, Brain,
  FileQuestion, ChevronDown, ChevronUp, Lightbulb,
} from "lucide-react";
import { COURSES } from "./data/courses.js";
import { TOPIC_CONTENT } from "./data/topicContent.js";
import "./NormalPractice.css";

const diffColor = { Easy: "#16a34a", Medium: "#d97706", Hard: "#dc2626" };
const diffBg    = { Easy: "#dcfce7", Medium: "#fef9c3", Hard: "#fee2e2" };
const lvlColor  = { Beginner: "#0284c7", Intermediate: "#d97706", Advanced: "#dc2626" };
const lvlBg     = { Beginner: "#e0f2fe", Intermediate: "#fef9c3", Advanced: "#fee2e2" };

/* ─── helpers ─── */
function generateProblems(topic) {
  const diffs = ["Easy","Easy","Medium","Medium","Medium","Hard","Hard"];
  return Array.from({ length: Math.min(topic.problems, 10) }, (_, i) => ({
    id: i+1, title: `${topic.title} — Problem ${i+1}`,
    difficulty: diffs[i % diffs.length], solved: false,
    tags: [topic.title.split(" ")[0]], description: `Practice problem ${i+1} for ${topic.title}.`, hint: "",
  }));
}

/* ─── sub-components ─── */
function ConceptCard({ concept }) {
  const [open, setOpen] = useState(false);
  return (
    <div className="np-concept-card">
      <button className="np-concept-header" onClick={() => setOpen(o => !o)}>
        <div className="np-concept-title-row">
          <Lightbulb size={15} className="np-concept-icon" />
          <span>{concept.title}</span>
        </div>
        {open ? <ChevronUp size={16} /> : <ChevronDown size={16} />}
      </button>
      {open && (
        <div className="np-concept-body">
          <p className="np-concept-explanation">{concept.explanation}</p>
          <ul className="np-key-points">
            {concept.keyPoints.map((kp, i) => (
              <li key={i}><CheckCircle size={12} className="np-kp-icon" />{kp}</li>
            ))}
          </ul>
          {concept.code && (
            <div className="np-code-block">
              <div className="np-code-header">
                <Code2 size={13} /> Code Example
              </div>
              <pre className="np-code"><code>{concept.code}</code></pre>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

function QuizSection({ quiz }) {
  const [answers, setAnswers]   = useState({});
  const [revealed, setRevealed] = useState({});

  const choose = (qid, idx) => {
    if (revealed[qid]) return;
    setAnswers(a => ({ ...a, [qid]: idx }));
  };

  const reveal = (qid) => setRevealed(r => ({ ...r, [qid]: true }));

  const score = quiz.filter(q => answers[q.id] === q.answer).length;

  return (
    <div className="np-quiz-section">
      <div className="np-quiz-header">
        <FileQuestion size={16} /> Quiz — {quiz.length} Questions
        {Object.keys(revealed).length === quiz.length && (
          <span className="np-quiz-score">Score: {score}/{quiz.length}</span>
        )}
      </div>
      {quiz.map((q, qi) => {
        const chosen   = answers[q.id];
        const isRev    = revealed[q.id];
        return (
          <div key={q.id} className="np-quiz-q">
            <p className="np-quiz-question"><span className="np-quiz-num">Q{qi+1}.</span> {q.question}</p>
            <div className="np-quiz-options">
              {q.options.map((opt, oi) => {
                let cls = "np-quiz-opt";
                if (isRev) {
                  if (oi === q.answer)  cls += " np-opt-correct";
                  else if (oi === chosen) cls += " np-opt-wrong";
                } else if (oi === chosen) cls += " np-opt-chosen";
                return (
                  <button key={oi} className={cls} onClick={() => choose(q.id, oi)}>
                    <span className="np-opt-letter">{String.fromCharCode(65+oi)}</span>
                    {opt}
                  </button>
                );
              })}
            </div>
            {chosen !== undefined && !isRev && (
              <button className="np-reveal-btn" onClick={() => reveal(q.id)}>Check Answer</button>
            )}
            {isRev && (
              <div className="np-quiz-explanation">
                <Lightbulb size={13} /> {q.explanation}
              </div>
            )}
          </div>
        );
      })}
    </div>
  );
}

/* ─── main component ─── */
export default function NormalPractice() {
  const navigate = useNavigate();
  const [search, setSearch]             = useState("");
  const [selectedCourse, setCourse]     = useState(null);
  const [selectedTopic, setTopic]       = useState(null);
  const [view, setView]                 = useState("learn"); // "learn" | "problems"
  const [expandedProblem, setExpandedP] = useState(null);

  const filtered = COURSES.filter(c =>
    c.title.toLowerCase().includes(search.toLowerCase()) ||
    c.description.toLowerCase().includes(search.toLowerCase())
  );

  const content  = selectedTopic ? (TOPIC_CONTENT[selectedTopic.id] || null) : null;
  const problems = content ? content.problems : (selectedTopic ? generateProblems(selectedTopic) : []);
  const hasQuiz  = content?.quiz?.length > 0;

  const goBack = () => {
    if (selectedTopic) { setTopic(null); setView("learn"); setExpandedP(null); }
    else if (selectedCourse) setCourse(null);
    else navigate("/home");
  };

  return (
    <div className="np-root">
      {/* ── HEADER ── */}
      <header className="np-header">
        <div className="np-header-inner">
          <div className="np-logo" onClick={() => navigate("/home")}>
            <div className="np-logo-icon"><Zap size={15} /></div>
            <span>Prep<b>Wise</b></span>
          </div>

          <div className="np-breadcrumb">
            <button className="np-crumb" onClick={() => { setCourse(null); setTopic(null); }}>Courses</button>
            {selectedCourse && (
              <><ChevronRight size={13} className="np-crumb-sep" />
              <button className="np-crumb" onClick={() => { setTopic(null); setView("learn"); }}>{selectedCourse.title}</button></>
            )}
            {selectedTopic && (
              <><ChevronRight size={13} className="np-crumb-sep" />
              <span className="np-crumb np-crumb--active">{selectedTopic.title}</span></>
            )}
          </div>

          <button className="np-back-btn" onClick={goBack}>
            <ArrowLeft size={14} /> {selectedTopic ? selectedCourse.title : selectedCourse ? "Courses" : "Dashboard"}
          </button>
        </div>
      </header>

      <main className="np-main">

        {/* ══ LEVEL 1: COURSE LIST ══ */}
        {!selectedCourse && (
          <>
            <div className="np-hero">
              <div className="np-hero-icon"><BookOpen size={26} /></div>
              <h1 className="np-hero-title">Normal Practice</h1>
              <p className="np-hero-sub">Choose a course and start solving problems at your own pace.</p>
              <div className="np-search-wrap">
                <Search size={15} className="np-search-icon" />
                <input className="np-search" placeholder="Search courses..." value={search} onChange={e => setSearch(e.target.value)} />
                {search && <button className="np-search-clear" onClick={() => setSearch("")}><X size={13} /></button>}
              </div>
            </div>

            <div className="np-stats-bar">
              <div className="np-stat"><span className="np-stat-n">{COURSES.length}</span><span className="np-stat-l">Courses</span></div>
              <div className="np-stat"><span className="np-stat-n">{COURSES.reduce((a,c)=>a+c.totalProblems,0)}</span><span className="np-stat-l">Problems</span></div>
              <div className="np-stat"><span className="np-stat-n">{COURSES.reduce((a,c)=>a+c.topics.reduce((b,t)=>b+t.solved,0),0)}</span><span className="np-stat-l">Solved</span></div>
              <div className="np-stat"><span className="np-stat-n">{COURSES.reduce((a,c)=>a+c.topics.length,0)}</span><span className="np-stat-l">Topics</span></div>
            </div>

            <div className="np-course-grid">
              {filtered.map(course => {
                const Icon   = course.icon || BookOpen;
                const solved = course.topics.reduce((a,t)=>a+t.solved,0);
                const pct    = Math.round((solved/course.totalProblems)*100);
                return (
                  <div key={course.id} className="np-course-card" onClick={() => setCourse(course)}>
                    <div className="np-course-card-top">
                      <div className="np-course-icon" style={{ background: course.gradient, boxShadow: `0 6px 18px ${course.shadow}` }}>
                        <Icon size={22} color="#fff" />
                      </div>
                      <span className="np-tag" style={{ color: course.tagColor, background: course.tagColor+"18" }}>{course.tag}</span>
                    </div>
                    <h3 className="np-course-title">{course.title}</h3>
                    <p className="np-course-desc">{course.description}</p>
                    <div className="np-course-meta">
                      <span><BookOpen size={12}/> {course.topics.length} topics</span>
                      <span><BarChart2 size={12}/> {course.totalProblems} problems</span>
                      {course.type === "theory" && <span className="np-theory-badge"><Brain size={11}/> Theory + Quiz</span>}
                    </div>
                    <div className="np-progress-wrap">
                      <div className="np-progress-bar"><div className="np-progress-fill" style={{ width:`${pct}%`, background: course.gradient }}/></div>
                      <span className="np-progress-pct">{pct}%</span>
                    </div>
                    <button className="np-course-btn" style={{ background: course.gradient, boxShadow:`0 4px 14px ${course.shadow}` }}>
                      Start <ChevronRight size={13}/>
                    </button>
                  </div>
                );
              })}
              {filtered.length === 0 && <div className="np-empty">No courses match "<strong>{search}</strong>"</div>}
            </div>
          </>
        )}

        {/* ══ LEVEL 2: TOPIC LIST ══ */}
        {selectedCourse && !selectedTopic && (
          <>
            <div className="np-section-hero" style={{ background: selectedCourse.gradient }}>
              <div className="np-section-hero-icon">
                {(() => { const Icon = selectedCourse.icon || BookOpen; return <Icon size={28} color="#fff"/>; })()}
              </div>
              <div>
                <h2 className="np-section-hero-title">{selectedCourse.title}</h2>
                <p className="np-section-hero-sub">{selectedCourse.description}</p>
              </div>
            </div>

            <div className="np-topic-list">
              {selectedCourse.topics.map((topic, i) => {
                const locked = i > 0 && selectedCourse.topics[i-1].solved === 0;
                const pct    = Math.round((topic.solved/topic.problems)*100);
                const hasContent = !!TOPIC_CONTENT[topic.id];
                return (
                  <div key={topic.id} className={`np-topic-row${locked?" np-topic-row--locked":""}`}
                    onClick={() => !locked && (setTopic(topic), setView("learn"))}>
                    <div className="np-topic-num">{i+1}</div>
                    <div className="np-topic-info">
                      <div className="np-topic-title-row">
                        <span className="np-topic-title">{topic.title}</span>
                        <span className="np-level-badge" style={{ color: lvlColor[topic.difficulty], background: lvlBg[topic.difficulty] }}>{topic.difficulty}</span>
                        {hasContent && selectedCourse.type==="theory" && <span className="np-quiz-chip"><FileQuestion size={10}/> Quiz</span>}
                      </div>
                      <div className="np-topic-meta">
                        <span><BarChart2 size={11}/> {topic.problems} problems</span>
                        <span><CheckCircle size={11}/> {topic.solved} solved</span>
                        <span><Clock size={11}/> ~{topic.problems*15} min</span>
                      </div>
                      <div className="np-topic-progress">
                        <div className="np-progress-bar"><div className="np-progress-fill" style={{ width:`${pct}%`, background: selectedCourse.gradient }}/></div>
                        <span className="np-progress-pct">{pct}%</span>
                      </div>
                    </div>
                    <div className="np-topic-action">
                      {locked
                        ? <div className="np-lock-icon"><Lock size={15}/></div>
                        : <button className="np-topic-btn" style={{ background: selectedCourse.gradient }}><Play size={13}/> Start</button>
                      }
                    </div>
                  </div>
                );
              })}
            </div>
          </>
        )}

        {/* ══ LEVEL 3: TOPIC DETAIL (Learn + Problems) ══ */}
        {selectedTopic && (
          <>
            {/* Tab bar */}
            <div className="np-tab-bar">
              <button className={`np-tab${view==="learn"?" np-tab--active":""}`} onClick={() => setView("learn")}>
                <Brain size={14}/> Learn & Concepts
              </button>
              <button className={`np-tab${view==="problems"?" np-tab--active":""}`} onClick={() => setView("problems")}>
                <Code2 size={14}/> Problems ({problems.length})
              </button>
              {hasQuiz && (
                <button className={`np-tab${view==="quiz"?" np-tab--active":""}`} onClick={() => setView("quiz")}>
                  <FileQuestion size={14}/> Quiz ({content.quiz.length})
                </button>
              )}
            </div>

            {/* ── LEARN VIEW ── */}
            {view === "learn" && content && (
              <div className="np-learn-view">
                <h2 className="np-learn-title">{content.title}</h2>
                <p className="np-learn-sub">{content.concepts.length} concepts · {problems.length} problems{hasQuiz ? ` · ${content.quiz.length} quiz questions` : ""}</p>
                {content.concepts.map(c => <ConceptCard key={c.id} concept={c}/>)}
                <button className="np-goto-problems" onClick={() => setView("problems")}>
                  Practice Problems <ChevronRight size={15}/>
                </button>
              </div>
            )}

            {view === "learn" && !content && (
              <div className="np-no-content">
                <Brain size={40}/>
                <h3>Content Coming Soon</h3>
                <p>Detailed concepts for this topic are being prepared.</p>
                <button className="np-goto-problems" onClick={() => setView("problems")}>Go to Problems <ChevronRight size={15}/></button>
              </div>
            )}

            {/* ── QUIZ VIEW ── */}
            {view === "quiz" && hasQuiz && <QuizSection quiz={content.quiz}/>}

            {/* ── PROBLEMS VIEW ── */}
            {view === "problems" && (
              <>
                <div className="np-problem-header">
                  <div>
                    <h2 className="np-problem-title">{selectedTopic.title}</h2>
                    <p className="np-problem-sub">{problems.length} problems · {problems.filter(p=>p.solved).length} solved</p>
                  </div>
                  <div className="np-problem-stats">
                    {["Easy","Medium","Hard"].map(d => (
                      <span key={d} className="np-diff-pill" style={{ color: diffColor[d], background: diffBg[d] }}>
                        {d}: {problems.filter(p=>p.difficulty===d).length}
                      </span>
                    ))}
                  </div>
                </div>

                <div className="np-problem-list">
                  {problems.map((p, i) => (
                    <div key={p.id} className="np-problem-card">
                      <div className="np-problem-row" onClick={() => setExpandedP(expandedProblem===p.id ? null : p.id)}>
                        <div className="np-problem-status">
                          {p.solved ? <CheckCircle size={17} className="np-solved-icon"/> : <Circle size={17} className="np-unsolved-icon"/>}
                        </div>
                        <span className="np-problem-num">{i+1}</span>
                        <span className="np-problem-name">{p.title}</span>
                        <div className="np-problem-tags">
                          {p.tags.map(t => <span key={t} className="np-tag-chip">{t}</span>)}
                        </div>
                        <span className="np-diff-badge" style={{ color: diffColor[p.difficulty], background: diffBg[p.difficulty] }}>{p.difficulty}</span>
                        <ChevronDown size={14} className={`np-expand-icon${expandedProblem===p.id?" np-expand-icon--open":""}`}/>
                      </div>
                      {expandedProblem === p.id && (
                        <div className="np-problem-detail">
                          <p className="np-problem-desc">{p.description}</p>
                          {p.hint && (
                            <div className="np-hint">
                              <Lightbulb size={13}/> <strong>Hint:</strong> {p.hint}
                            </div>
                          )}
                          <button className="np-solve-btn">Solve Problem <ChevronRight size={13}/></button>
                        </div>
                      )}
                    </div>
                  ))}
                </div>
              </>
            )}
          </>
        )}

      </main>
    </div>
  );
}
