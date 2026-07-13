function ChatWindow({ messages }){
    return(
        <div className="chat-window">

            {messages.map((message, index) => (
                
                <div key={index}
                    className={message.role === "user" ? "message-row user" : "message-row bot"}>
                    
                    <div className="message-bubble">    
                        
                        {message.content}
                
                    </div>
                
                </div>
            ))}

        </div>
    );
}

export default ChatWindow;