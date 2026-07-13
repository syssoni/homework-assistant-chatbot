function ChatInput({
    input,
    setInput,
    handleSend,
    handleEvaluate,
    loading
}) {
    return (

        <div className="chat-input-container">
            
            <textarea 
                placeholder="Ask explanation, questions, make quizes or tests with the uploaded material. Remember to use keywords like quiz or test in prompt for making quiz or test"
                value={input}
                onChange={(event) => setInput(event.target.value)} />
                
            <button 
                    onClick={handleSend} 
                    disabled={loading}>
                        {loading ? "Sending..." : "Send"}
            </button>

            <button 
                    onClick={handleEvaluate} 
                    disabled={loading}>
                        {loading ? "Evaluating..." : "Evaluate"}
            </button>
        </div>

    );
}

export default ChatInput;