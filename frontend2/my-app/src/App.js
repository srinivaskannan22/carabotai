import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import './App.css';

import Carabot from './components/carabot';
import Chatbot from './components/chatbot';

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Carabot />} />
        <Route path="/chatbot" element={<Chatbot />} />
      </Routes>
    </Router>
  );
}

export default App;
