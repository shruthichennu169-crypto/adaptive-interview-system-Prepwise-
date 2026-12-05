
import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { ArrowLeft, BookOpen, Code2 } from "lucide-react";

const languages = ["Java", "Python", "C"];
const types = ["All", "Coding", "MCQ", "Theory", "Output Based"];
const difficulties = ["All", "Easy", "Medium", "Hard"];

export default function LearningPage() {
  const navigate = useNavigate();
  const { subjectId, topicId } = useParams();

  const [language, setLanguage] = useState("Java");
  const [tab, setTab] = useState("Learn");
  const [lessons, setLessons] = useState([]);
  const [questions, setQuestions] = useState([]);
  const [solutions, setSolutions] = useState({
    Java: [],
    Python: [],
    C: []
  });
  const [type, setType] = useState("All");
  const [difficulty, setDifficulty] = useState("All");
  const [answers, setAnswers] = useState({});
  const [revealed, setRevealed] = useState({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let active = true;

    async function loadData() {
      setLoading(true);
      setError("");
      setLessons([]);
      setQuestions([]);
      setSolutions({ Java: [], Python: [], C: [] });
      setAnswers({});
      setRevealed({});

      try {
        if (!topicId || subjectId?.toUpperCase() !== "DSA") {
          throw new Error("Invalid subject or topic.");
        }

        const [lessonResponse, questionResponse] = await Promise.all([
          fetch(`/data/dsa/learning-materials/${topicId}.json`),
          fetch(`/data/dsa/questions/${topicId}.json`)
        ]);

        if (!lessonResponse.ok) {
          throw new Error(`Learning file not found: ${topicId}.json`);
        }

        if (!questionResponse.ok) {
          throw new Error(`Question file not found: ${topicId}.json`);
        }

        const [lessonData, questionData] = await Promise.all([
          lessonResponse.json(),
          questionResponse.json()
        ]);

        const solutionData = await Promise.all(
          languages.map(async lang => {
            try {
              const response = await fetch(
                `/data/dsa/solutions/${topicId}/${lang.toLowerCase()}.json`
              );

              const contentType =
                response.headers.get("content-type") || "";

              if (
                !response.ok ||
                !contentType.includes("application/json")
              ) {
                return { solutions: [] };
              }

              return await response.json();
            } catch {
              return { solutions: [] };
            }
          })
        );

        if (!active) return;

        setLessons(lessonData.lessons || []);

        // Normalize question data for all question types.
        const normalizedQuestions = (questionData.questions || []).map(q => {
          const questionType =
            q.questionType ||
            (q.type === "Theory and Interview" ? "Theory" : q.type);

          let options = q.options || [];

          // Convert A), B), C), D) text into MCQ options.
          if (questionType === "MCQ" && options.length === 0) {
            options = String(q.sampleInput || "")
              .split("|")
              .map(item => item.trim())
              .filter(Boolean)
              .map(item => {
                const match = item.match(/^([A-D])\)\s*(.*)$/);

                return match
                  ? { optionId: match[1], text: match[2] }
                  : null;
              })
              .filter(Boolean);
          }

          // Convert theory answers into expected answer points.
          let expectedAnswerPoints = q.expectedAnswerPoints || [];

          if (
            questionType === "Theory" &&
            expectedAnswerPoints.length === 0
          ) {
            expectedAnswerPoints = [
              q.sampleOutput || q.explanation
            ].filter(Boolean);
          }

          // Generated MCQ and Output Based answers use sampleOutput.
          const correctAnswer =
            q.correctAnswer ||
            (["MCQ", "Output Based"].includes(questionType)
              ? q.sampleOutput
              : undefined);

          return {
            ...q,
            questionType,
            options,
            correctAnswer,
            expectedAnswerPoints
          };
        });

        setQuestions(normalizedQuestions);

        setSolutions({
          Java: solutionData[0].solutions || [],
          Python: solutionData[1].solutions || [],
          C: solutionData[2].solutions || []
        });
      } catch (err) {
        if (active) setError(err.message);
      } finally {
        if (active) setLoading(false);
      }
    }

    loadData();

    return () => {
      active = false;
    };
  }, [subjectId, topicId]);

  const topicName = (topicId || "")
    .split("-")
    .map(word => word.charAt(0).toUpperCase() + word.slice(1))
    .join(" ");

  const filteredQuestions = questions.filter(q =>
    (type === "All" || q.questionType === type) &&
    (difficulty === "All" || q.difficulty === difficulty)
  );

  const getSolution = questionId =>
    solutions[language]?.find(s => s.questionId === questionId);

  const checkAnswer = question => {
    const submitted = String(answers[question.questionId] || "")
      .trim()
      .toUpperCase()
      .replace(/\s+/g, " ");

    const expected = String(question.correctAnswer || "")
      .trim()
      .toUpperCase()
      .replace(/\s+/g, " ");

    return submitted !== "" && submitted === expected;
  };

  const cardStyle = {
    background: "white",
    padding: "24px",
    borderRadius: "12px",
    marginBottom: "20px",
    border: "1px solid #e2e8f0"
  };

  const buttonStyle = active => ({
    padding: "10px 20px",
    border: "none",
    borderRadius: "8px",
    cursor: "pointer",
    fontWeight: "bold",
    background: active ? "#6d28d9" : "#ddd6fe",
    color: active ? "white" : "#1e1b4b"
  });

  return (
    <div style={{
      minHeight: "100vh",
      background: "#f5f3ff",
      padding: "35px",
      fontFamily: "Arial, sans-serif",
      color: "#1e1b4b"
    }}>
      <button
        onClick={() => navigate(`/practice/${subjectId}`)}
        style={{
          border: "none",
          background: "transparent",
          color: "#6d28d9",
          cursor: "pointer",
          fontSize: "15px"
        }}
      >
        <ArrowLeft size={16} /> Back to Topics
      </button>

      <h1>{topicName}</h1>
      <p style={{ color: "#64748b" }}>
        Learn concepts and practise placement-level questions.
      </p>

      {loading && <p>Loading {topicName} content...</p>}

      {error && (
        <p style={{ color: "#dc2626" }}>
          Unable to load content: {error}
        </p>
      )}

      {!loading && !error && (
        <>
          <div style={{
            display: "flex",
            gap: "12px",
            margin: "25px 0",
            flexWrap: "wrap"
          }}>
            {["Learn", "Practice"].map(item => (
              <button
                key={item}
                onClick={() => setTab(item)}
                style={buttonStyle(tab === item)}
              >
                {item === "Learn"
                  ? <BookOpen size={16} />
                  : <Code2 size={16} />}
                {" "}{item}
              </button>
            ))}
          </div>

          {tab === "Learn" && (
            <>
              <div style={cardStyle}>
                <h3>Choose Programming Language</h3>

                <div style={{
                  display: "flex",
                  gap: "12px",
                  flexWrap: "wrap"
                }}>
                  {languages.map(lang => (
                    <button
                      key={lang}
                      onClick={() => setLanguage(lang)}
                      style={buttonStyle(language === lang)}
                    >
                      {lang}
                    </button>
                  ))}
                </div>
              </div>

              <h2>{lessons.length} Lessons</h2>

              {lessons.map((lesson, index) => {
                const implementation = lesson.implementations?.[language];

                return (
                  <div
                    key={lesson.lessonId || index}
                    style={cardStyle}
                  >
                    <p style={{
                      color: "#7c3aed",
                      fontWeight: "bold"
                    }}>
                      LESSON {index + 1} · {lesson.difficulty}
                    </p>

                    <h2>{lesson.title}</h2>
                    <p>{lesson.explanation}</p>

                    <h3>Key Points</h3>
                    <ul>
                      {lesson.keyPoints?.map((point, i) => (
                        <li key={i}>{point}</li>
                      ))}
                    </ul>

                    <h3>Example</h3>
                    <p><b>Problem:</b> {lesson.example?.problem}</p>
                    <p><b>Input:</b> {lesson.example?.input}</p>
                    <p><b>Output:</b> {lesson.example?.output}</p>

                    <h3>Pseudocode</h3>
                    <ol>
                      {lesson.pseudocode?.map((step, i) => (
                        <li key={i}>{step}</li>
                      ))}
                    </ol>

                    <h3>{language} Implementation</h3>

                    {implementation ? (
                      <>
                        <pre style={{
                          background: "#1e1b4b",
                          color: "white",
                          padding: "18px",
                          borderRadius: "10px",
                          overflowX: "auto",
                          lineHeight: "1.6"
                        }}>
                          <code>{implementation.code}</code>
                        </pre>

                        <p>{implementation.explanation}</p>
                      </>
                    ) : (
                      <p>Code not available.</p>
                    )}

                    <h3>Complexity</h3>
                    <p>Time: <b>{lesson.complexity?.time}</b></p>
                    <p>Space: <b>{lesson.complexity?.space}</b></p>

                    <h3>Common Mistakes</h3>
                    <ul>
                      {lesson.commonMistakes?.map((mistake, i) => (
                        <li key={i}>{mistake}</li>
                      ))}
                    </ul>
                  </div>
                );
              })}
            </>
          )}

          {tab === "Practice" && (
            <>
              <h2>{topicName} Practice</h2>
              <p>{filteredQuestions.length} questions available</p>

              <div style={{
                ...cardStyle,
                display: "flex",
                gap: "15px",
                flexWrap: "wrap"
              }}>
                <div>
                  <h4>Question Type</h4>
                  <select
                    value={type}
                    onChange={e => setType(e.target.value)}
                    style={{
                      padding: "10px",
                      borderRadius: "8px"
                    }}
                  >
                    {types.map(t => (
                      <option key={t}>{t}</option>
                    ))}
                  </select>
                </div>

                <div>
                  <h4>Difficulty</h4>
                  <select
                    value={difficulty}
                    onChange={e => setDifficulty(e.target.value)}
                    style={{
                      padding: "10px",
                      borderRadius: "8px"
                    }}
                  >
                    {difficulties.map(d => (
                      <option key={d}>{d}</option>
                    ))}
                  </select>
                </div>
              </div>

              {filteredQuestions.map((q, index) => {
                const solution = getSolution(q.questionId);
                const isChoice = q.questionType === "MCQ";

                return (
                  <div
                    key={q.questionId || index}
                    style={cardStyle}
                  >
                    <p style={{
                      color: "#7c3aed",
                      fontWeight: "bold"
                    }}>
                      QUESTION {index + 1} · {q.questionType} · {q.difficulty}
                    </p>

                    <h3>{q.title}</h3>
                    <p>{q.description}</p>

                    {q.code && (
                      <pre style={{
                        background: "#1e1b4b",
                        color: "white",
                        padding: "15px",
                        borderRadius: "8px",
                        overflowX: "auto"
                      }}>
                        {typeof q.code === "string"
                          ? q.code
                          : q.code[language] || q.code.C || ""}
                      </pre>
                    )}

                    {q.questionType === "Coding" && (
                      <>
                        <p><b>Input:</b> {q.inputFormat}</p>
                        <p><b>Output:</b> {q.outputFormat}</p>
                        <p><b>Constraints:</b> {q.constraints}</p>

                        <h4>Sample Test Cases</h4>

                        {(q.sampleTestCases || (
                          q.sampleInput !== undefined
                            ? [{
                                input: q.sampleInput,
                                output: q.sampleOutput
                              }]
                            : []
                        )).map((test, i) => (
                          <div key={i}>
                            <p><b>Input:</b></p>
                            <pre>{test.input}</pre>
                            <p><b>Output:</b></p>
                            <pre>{test.output}</pre>
                          </div>
                        ))}

                        <button
                          style={buttonStyle(revealed[q.questionId])}
                          onClick={() => setRevealed(prev => ({
                            ...prev,
                            [q.questionId]: !prev[q.questionId]
                          }))}
                        >
                          {revealed[q.questionId]
                            ? "Hide Solution"
                            : "Show Solution"}
                        </button>

                        {revealed[q.questionId] && (
                          <div>
                            <h4>Solution Language</h4>

                            <div style={{
                              display: "flex",
                              gap: "10px",
                              marginBottom: "15px",
                              flexWrap: "wrap"
                            }}>
                              {languages.map(lang => (
                                <button
                                  key={lang}
                                  onClick={() => setLanguage(lang)}
                                  style={buttonStyle(language === lang)}
                                >
                                  {lang}
                                </button>
                              ))}
                            </div>

                            {solution ? (
                              <>
                                <p>
                                  <b>Approach:</b> {solution.approach}
                                </p>
                                <p>
                                  <b>Time:</b> {solution.timeComplexity}
                                </p>
                                <p>
                                  <b>Space:</b> {solution.spaceComplexity}
                                </p>

                                <pre style={{
                                  background: "#1e1b4b",
                                  color: "white",
                                  padding: "15px",
                                  borderRadius: "8px",
                                  overflowX: "auto"
                                }}>
                                  <code>
                                    {solution.sourceCode || solution.code}
                                  </code>
                                </pre>
                              </>
                            ) : (
                              <p>
                                Solution not available for {language} yet.
                              </p>
                            )}
                          </div>
                        )}
                      </>
                    )}

                    {isChoice && (
                      <>
                        {q.options?.map(option => (
                          <label
                            key={option.optionId}
                            style={{
                              display: "block",
                              padding: "9px",
                              margin: "7px 0",
                              background: "#f5f3ff",
                              borderRadius: "7px",
                              cursor: "pointer"
                            }}
                          >
                            <input
                              type="radio"
                              name={q.questionId}
                              value={option.optionId}
                              checked={
                                answers[q.questionId] === option.optionId
                              }
                              onChange={e => setAnswers(prev => ({
                                ...prev,
                                [q.questionId]: e.target.value
                              }))}
                            />
                            {" "}{option.optionId}. {option.text}
                          </label>
                        ))}

                        <button
                          style={buttonStyle(false)}
                          onClick={() => setRevealed(prev => ({
                            ...prev,
                            [q.questionId]: true
                          }))}
                        >
                          Check Answer
                        </button>

                        {revealed[q.questionId] && (
                          <p style={{
                            color: checkAnswer(q)
                              ? "#15803d"
                              : "#dc2626"
                          }}>
                            {checkAnswer(q)
                              ? "Correct!"
                              : `Incorrect. Correct answer: ${q.correctAnswer}`}
                            <br />
                            {q.explanation}
                          </p>
                        )}
                      </>
                    )}

                    {q.questionType === "Output Based" && (
                      <>
                        <p><b>Predict the output:</b></p>

                        <pre style={{
                          background: "#1e1b4b",
                          color: "white",
                          padding: "15px",
                          borderRadius: "8px",
                          whiteSpace: "pre-wrap",
                          overflowX: "auto"
                        }}>
                          {q.sampleInput || q.code || ""}
                        </pre>

                        <input
                          type="text"
                          placeholder="Enter your predicted output"
                          value={answers[q.questionId] || ""}
                          onChange={e => setAnswers(prev => ({
                            ...prev,
                            [q.questionId]: e.target.value
                          }))}
                          style={{
                            width: "100%",
                            boxSizing: "border-box",
                            padding: "10px",
                            margin: "10px 0",
                            border: "1px solid #c4b5fd",
                            borderRadius: "7px"
                          }}
                        />

                        <button
                          style={buttonStyle(false)}
                          onClick={() => setRevealed(prev => ({
                            ...prev,
                            [q.questionId]: true
                          }))}
                        >
                          Check Output
                        </button>

                        {revealed[q.questionId] && (
                          <p style={{
                            color: checkAnswer(q)
                              ? "#15803d"
                              : "#dc2626"
                          }}>
                            {checkAnswer(q)
                              ? "Correct!"
                              : `Incorrect. Expected output: ${q.correctAnswer}`}
                            <br />
                            {q.explanation}
                          </p>
                        )}
                      </>
                    )}

                    {q.questionType === "Theory" && (
                      <>
                        <button
                          style={buttonStyle(false)}
                          onClick={() => setRevealed(prev => ({
                            ...prev,
                            [q.questionId]: !prev[q.questionId]
                          }))}
                        >
                          {revealed[q.questionId]
                            ? "Hide Expected Points"
                            : "Show Expected Answer Points"}
                        </button>

                        {revealed[q.questionId] && (
                          <ul>
                            {(q.expectedAnswerPoints || []).map((point, i) => (
                              <li key={i}>{point}</li>
                            ))}
                          </ul>
                        )}
                      </>
                    )}
                  </div>
                );
              })}

              {filteredQuestions.length === 0 && (
                <p>No questions match these filters.</p>
              )}
            </>
          )}
        </>
      )}
    </div>
  );
}
