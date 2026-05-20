import React, { useState } from "react";

export default function Sidebar({chat,setChat,setSelectedChat,setMessages,selectedChat}) {


  const handleNew =()=>{
 setSelectedChat(`chat${chat.length+1}`)
 setMessages([
    { role: "assistant", content: "Hi! How can I help you?" }
  ])
  let chatHistory =[
    ...chat,{name:`chat${chat.length+1}`, message:[
    { role: "assistant", content: "Hi! How can I help you?" }
  ]}
  ]
  localStorage.setItem("chat",JSON.stringify(chatHistory))
   setChat(chatHistory)
   
  }



  return (
    <div className="sidebar">
      <h2>Chats</h2>
      <button className="new-chat" onClick={handleNew}>+ New Chat</button>
      <ul>
        {chat.map((item,i)=>(
           <li key={i} onClick={()=>{setSelectedChat(item.name)
            setMessages(item.message)
           }}>{item.name}</li>
        ))}
       
       
      </ul>
    </div>
  );
}