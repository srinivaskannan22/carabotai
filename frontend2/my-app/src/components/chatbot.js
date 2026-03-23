import React, { useState, useRef, useEffect } from "react";
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome';
import { faPaperPlane, faMicrophone, faTrash, faArrowLeft } from '@fortawesome/free-solid-svg-icons';
import { useNavigate } from "react-router-dom";
import { gsap } from "gsap";

export default function Chatbot() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const chatbotRef = useRef(null);
  const contentRef = useRef(null);
  const messagesEndRef = useRef(null);
  const navigate = useNavigate();

  // Hardcoded for now as per user requirement, but could be dynamic
  const userId = "user21223";
  const sessionId = "2123";
  const baseUrl = "http://localhost:8000/v1/chat";

  useEffect(() => {
    // Initialize session
    const initSession = async () => {
      console.log(`Initializing session at: ${baseUrl}/create_session?session_id=${sessionId}&user_id=${userId}`);
      try {
        const response = await fetch(`${baseUrl}/create_session?session_id=${sessionId}&user_id=${userId}`);
        if (response.ok) {
          console.log("Session initialized successfully");
        } else {
          console.error("Session initialization failed with status:", response.status);
        }
      } catch (error) {
        console.error("Failed to initialize session:", error);
      }
    };
    initSession();
  }, []);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const handleSend = async () => {
    if (input.trim() === "" || isLoading) return;

    const userMessage = { role: "user", text: input };
    setMessages((prev) => [...prev, userMessage]);
    setInput("");
    setIsLoading(true);

    // Initial animation if first message
    if (messages.length === 0) {
      gsap.to(contentRef.current, {
        opacity: 0,
        y: -20,
        duration: 0.5,
        ease: "power2.out",
        onComplete: () => {
          contentRef.current.style.display = "none";
        },
      });
    }

    try {
      console.log(`Sending request to: ${baseUrl}/chat/${userId}/${sessionId}?prompt=${encodeURIComponent(input)}`);
      const response = await fetch(`${baseUrl}/chat/${userId}/${sessionId}?prompt=${encodeURIComponent(input)}`);
      
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      
      const data = await response.json();
      console.log("Response data:", data);
      
      let botResponse = "";
      
      if (data.success && data.data) {
        // Extract main message
        botResponse = data.data.message || "";
        
        // Extract result if present
        if (data.data.data && data.data.data.result) {
          try {
            const resultObj = typeof data.data.data.result === 'string' 
              ? JSON.parse(data.data.data.result) 
              : data.data.data.result;
              
            if (resultObj.message) {
              botResponse += "\n\n" + resultObj.message;
            }
            if (resultObj.table_data) {
              botResponse += "\n\n" + resultObj.table_data;
            }
          } catch (e) {
            console.error("Error parsing result JSON", e);
            botResponse += "\n\n" + (typeof data.data.data.result === 'string' ? data.data.data.result : JSON.stringify(data.data.data.result));
          }
        }
      } else {
        botResponse = data.message || JSON.stringify(data);
      }
      
      setMessages((prev) => [...prev, { role: "ai", text: botResponse }]);
    } catch (error) {
      console.error("Chat error:", error);
      setMessages((prev) => [...prev, { role: "ai", text: `Error: ${error.message}. Please check if the backend is running at ${baseUrl}.` }]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleDeleteSession = async () => {
    if (window.confirm("Are you sure you want to clear this chat session?")) {
      try {
        await fetch(`${baseUrl}/delete_session?session_id=${sessionId}&user_id=${userId}`);
        setMessages([]);
        if (contentRef.current) {
          contentRef.current.style.display = "block";
          gsap.to(contentRef.current, { opacity: 1, y: 0, duration: 0.5 });
        }
      } catch (error) {
        console.error("Delete error:", error);
      }
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === "Enter") handleSend();
  };

  return (
    <div id="root-chatbot2">
      <div id="root-chatbot">
         {/* Top Bar */}
         <div style={{ width: '100%', display: 'flex', justifyContent: 'space-between', marginBottom: '2rem', alignItems: 'center' }}>
            <div onClick={() => navigate("/")} style={{ cursor: 'pointer', color: 'var(--text-muted)' }}>
               <FontAwesomeIcon icon={faArrowLeft} /> Back
            </div>
            <div onClick={handleDeleteSession} className="icon-btn" title="Delete Session">
               <FontAwesomeIcon icon={faTrash} />
            </div>
         </div>

        <div id="content-chatbot" ref={contentRef}>
          <p>I'm ready to help you plan, study, bring ideas to life and more.</p>
        </div>

        <div id="chat-history">
          {messages.map((msg, index) => (
            <div key={index} className={`message ${msg.role}`}>
              {msg.text}
            </div>
          ))}
          {isLoading && <div className="message ai">Typing...</div>}
          <div ref={messagesEndRef} />
        </div>

        <div id="chatbot" ref={chatbotRef}>
          <input
            type="text"
            placeholder="Ask Carabot..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            disabled={isLoading}
          />
          <div className="icon-btn" onClick={handleSend}>
             <FontAwesomeIcon icon={faPaperPlane} />
          </div>
          <div className="icon-btn">
             <FontAwesomeIcon icon={faMicrophone} />
          </div>
        </div>
      </div>
    </div>
  );
}










