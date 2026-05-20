import React from "react";

export default function Message({ msg }) {
  return (
    <div className={`message ${msg.role}`}>
      <div className="bubble">
        {msg.content === "__typing__" ? (
          <div className="typing">
            <span></span>
            <span></span>
            <span></span>
          </div>
        ) : (
          msg.content
        )}
      </div>
    </div>
  );
}