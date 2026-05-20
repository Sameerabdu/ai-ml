import React, { useState } from "react";
import Sidebar from "./components/SideBar";
import ChatWindow from "./components/ChatWindow";
import "./App.css";
import axios from "axios";

export default function App() {
 
  const [messages, setMessages] = useState([
    { role: "assistant", content: "Hi! How can I help you?" }
  ]);
  const chatHistory = JSON.parse(localStorage.getItem("chat"))
  console.log(chatHistory,"chat history")
 const [chat,setChat] = useState(chatHistory?chatHistory:[])
 const [selectedChat,setSelectedChat] = useState(null)
 
const sendMessage = async (text) => {
    if (!text.trim()) return;

    const userMessage = { role: "user", content: text };
    const typingMessage = { role: "assistant", content: "__typing__" };

    // Add user + typing
    setMessages(prev => [...prev, userMessage, typingMessage]);

    try {
      const res = await axios.post(
        "http://localhost:8000/chat?prompt="+text
      );

      // Replace typing with actual response
      setMessages(prev => {
        const updated = [...prev];
        const index = updated.findIndex(m => m.content === "__typing__");
  let reply = res?.data?.reply 
  if (typeof(reply)== "object"){
       reply = JSON.stringify(reply)
        
  }
        if (index !== -1) {
          updated[index] = {
            role: "assistant",
            content: reply || "No response"
          };
        }
        let chatHistory = chat.map((item)=>{
          if(item.name !== selectedChat){
            return item
          }else{
            return {...item,message:updated}
          }
        })
        localStorage.setItem("chat",JSON.stringify(chatHistory))
        setChat(chatHistory)
   
        return updated;
      });
 
     

    } catch (e) {
      console.error(e);

      // Replace typing with error
      setMessages(prev => {
        const updated = [...prev];
        const index = updated.findIndex(m => m.content === "__typing__");

        if (index !== -1) {
          updated[index] = {
            role: "assistant",
            content: "⚠️ Error fetching response"
          };
        }

        return updated;
      });
    }
  };

  return (
    <div className="app">
      <Sidebar messages={messages} chat={chat} setChat={setChat} setSelectedChat={setSelectedChat} setMessages={setMessages} selectedChat={selectedChat}/>
      {selectedChat &&<ChatWindow messages={messages} onSend={sendMessage} />}
    </div>
  );
}