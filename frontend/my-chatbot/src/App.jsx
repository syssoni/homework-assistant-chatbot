import { useEffect, useState } from 'react'

import ChatWindow from "./components/ChatWindow"
import ChatInput from "./components/ChatInput"
import UploadSection from './components/UploadSection'
import PDFList from './components/PDFList'
import { sendMessage, fetchPDFs, evaluateAnswers } from './services/api'

import './App.css'

function App() {
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState("")
  const [pdfs, setPDFs] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState("")



  async function loadPDFs(){
    
    try {
      const data = await fetchPDFs()
      console.log(data)
      setPDFs(data.pdfs)
      setError("")
    }

    catch(error){
      setError(error.message)
    }
  }

  useEffect(() => { loadPDFs() }, [])



  async function handleSend() {

    if(!input.trim()){
      return
    }

    const userMessage = {
      
      role: "user",
      content: input

    }

    setMessages((previousMessages) => [
      ...previousMessages,
      userMessage
    ])

    setInput("")

    setLoading(true)

    setError("")

    try{

      const data = await sendMessage(userMessage.content)

      const botMessage = {
        role: "assistant",
        content: data.answer
      }

      setMessages((previousMessages) => [
        ...previousMessages,
        botMessage
      ])

      console.log(messages)
    }

    catch(error){

      setError(error.message)

    }

    finally {

      setLoading(false)
      }
    }


    async function handleEvaluate() {

    if (!input.trim()) {
        return;
    }

    setLoading(true);

    setError("");

    try {

        const data = await evaluateAnswers(input);

        const feedback = {
            role: "assistant",
            content: data.feedback
        };

        setMessages(previous => [
            ...previous,
            feedback
        ]);

        setInput("");

    }

    catch (error) {
        setError(error.message);
      } 

    finally {
        setLoading(false);
      }

    }

    return(
    <div className='app'>

        
        <h1>Homework Assistant Chatbot</h1>
    
        <UploadSection onUpload={loadPDFs} />
        
        <PDFList pdfs={pdfs} onDelete={loadPDFs} />
        
        {
          error && <p>{error}</p>
        }

        <ChatWindow messages={messages} />

        <ChatInput input={input} setInput={setInput} handleSend={handleSend} handleEvaluate={handleEvaluate} loading={loading} />

       
      </div>
    )
}

export default App