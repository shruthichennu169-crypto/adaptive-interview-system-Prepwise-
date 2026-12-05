
import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import { AuthProvider } from "./context/AuthContext";
import Login from "./pages/Login";
import Register from "./pages/Register";
import Dashboard from "./features/dashboard/Dashboard";
import ResumeUpload from "./features/mock-interview/ResumeUpload";
import NormalPractice from "./features/normal-practice/NormalPractice";
import AdaptivePractice from "./features/adaptive-practice/AdaptivePractice";

function App() {
  return (
    <BrowserRouter>
      <AuthProvider>
        <Routes>
          <Route path="/" element={<Navigate to="/login" replace />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route path="/home" element={<Dashboard />} />
          <Route path="/interview" element={<ResumeUpload />} />
          <Route path="/practice/normal" element={<NormalPractice />} />
          <Route path="/practice/adaptive" element={<AdaptivePractice />} />
          <Route path="*" element={<Navigate to="/login" replace />} />
        </Routes>
      </AuthProvider>
    </BrowserRouter>
  );
}

export default App;
