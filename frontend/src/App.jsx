import { useState } from "react"
function App() {

  const [message,setMessage] = useState("")
  const [response,setResponse] = useState("")


  const sendMessage = async ()=>{
     const res = await fetch("http://127.0.0.1:8000/chat",{
            method:"POST",
            
            headers:{
              "Content-Type" : "application/json"
            },

            body : JSON.stringify({
              message: message
            })
     })
     const data = await res.json()
     setResponse(data.response)

  }

  return (
     <div>

      <h1>AI Chatbot</h1>


      <input
      type="text"
      value={message}
      onChange = {(e) =>  setMessage(e.target.value)}
      placeholder="Ask Something...."
      />

      <button onClick={sendMessage}>
        Send
      </button>


      <p>
       The Response is : {response} 
      </p>

     </div>
  )
}

export default App
