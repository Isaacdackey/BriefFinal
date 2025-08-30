import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Home from "./pages/Home";
import Generate from "./pages/Generate";
import About from "./pages/About";

export default function App() {
  return (
    <Router>
      <div className="font-crimson">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/generate" element={<Generate />} />
          <Route path="/about" element={<About />} />
        </Routes>
      </div>
    </Router>
  );
}