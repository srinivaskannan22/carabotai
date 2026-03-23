import React from "react";
import { useNavigate } from "react-router-dom";
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome';
import { faArrowRight, faBoltLightning, faRobot, faShield } from '@fortawesome/free-solid-svg-icons';

const Carabot = () => {
  const navigate = useNavigate();

  return (
    <div className="root">
      {/* top content for button */}
      <div id="top-botton">
        <div id="colorid"></div>
        <span>Next Generation AI Assistant</span>
      </div>

      {/* Carabot AI headline */}
      <div id="carbot-content">
        <h1>
          Meet <span id="special-color">Carabot.<br /></span> your intelligent auto expert.
        </h1>
        <p>
          Experience the future of automotive assistance. From technical diagnostics to real-time cost optimization, Carabot is built to empower your journey.
        </p>
      </div>

      {/* carbot launch button */}
      <div id="carabot-launchbutton">
        <div id="carabot-firstbutton" onClick={() => navigate("/chatbot")} style={{ cursor: "pointer" }}>
          <span>Launch Interface</span>
          <FontAwesomeIcon icon={faArrowRight} />
        </div>

        <div id="carabot-secondbutton">
          <span>View Capabilities</span>
        </div>
      </div>

      {/* carbot insight button */}
      <div id="insigthbutton">
        <div className="feature-card">
          <div className="box-content" style={{ background: 'rgba(228, 1, 43, 0.15)', border: '1px solid rgba(228, 1, 43, 0.3)' }}>
            <FontAwesomeIcon icon={faBoltLightning} style={{ color: "#e4012b" }} />
          </div>
          <h1>Real-time Insights</h1>
          <p>
            Get instant answers to technical queries and operational data with our advanced LLM-powered engine.
          </p>
        </div>

        <div className="feature-card">
          <div className="box-content" style={{ background: 'rgba(81, 162, 255, 0.15)', border: '1px solid rgba(81, 162, 255, 0.3)' }}>
            <FontAwesomeIcon icon={faRobot} style={{ color: "#51a2ff" }} />
          </div>
          <h1>Voice Activated</h1>
          <p>
            Seamlessly interact with Carabot using natural voice commands through our high-fidelity Twilio integration.
          </p>
        </div>

        <div className="feature-card">
          <div className="box-content" style={{ background: 'rgba(0, 173, 120, 0.15)', border: '1px solid rgba(0, 173, 120, 0.3)' }}>
            <FontAwesomeIcon icon={faShield} style={{ color: "#00ad78" }} />
          </div>
          <h1>Document Analysis</h1>
          <p>
            Upload spreadsheets, reports, or manuals for deep historical analysis and cost forecasting.
          </p>
        </div>
      </div>
    </div>
  );
};

export default Carabot;