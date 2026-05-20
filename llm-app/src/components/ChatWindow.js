import React, { useEffect, useRef } from "react";
import Message from "./Message";
import InputBox from "./InputBox";

export default function ChatWindow({ messages, onSend }) {
  const endRef = useRef();

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  return (
    <div className="chat-window">
      <div className="messages">
        {messages.map((msg, i) => (
          <Message key={i} msg={msg} />
        ))}
        <div ref={endRef} />
      </div>
      <InputBox onSend={onSend} />
    </div>
  );
}