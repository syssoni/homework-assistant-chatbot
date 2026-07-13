const BASE_URL = "http://localhost:8000";


export async function sendMessage(question){
    
    const response = await fetch(
        `${BASE_URL}/chat` ,
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        }
    )

    if(!response.ok){
        
        const error = await response.json()

        throw new Error(error.detail || "failed to chat")
        
    }

    const data = await response.json()

    return data

};


export async function uploadPDF(file){
    
    const formData = new FormData()
    formData.append("file", file)

    const response = await fetch(
        `${BASE_URL}/upload`,
        {
            method: "POST",
            body: formData
        }
    )

    if(!response.ok){
        
        const error = await response.json()

        throw new Error(error.detail || "failed to upload pdf")

    }

    const data = await response.json()
    
    return data

};


export async function fetchPDFs(){
    
    const response = await fetch(
        `${BASE_URL}/pdfs`
    )

    if(!response.ok){
        
        const error = await response.json()

        throw new Error(error.detail || "failed to get pdf")
        
    }

    const data = await response.json()
    
    return data

};


export async function deletePDF(filename){

    const response = await fetch(

        `${BASE_URL}/pdfs/${filename}`,
        {
            method: "DELETE"
        }
    )

    if(!response.ok){
        
        const error = await response.json()

        throw new Error(error.detail || "failed to delete pdf")
        
    }

    const data = await response.json()

    return data

}

export async function evaluateAnswers(answers){

    const response = await fetch(
        
        `${BASE_URL}/evaluate`,
        
        {
            method: "POST",
            headers: { 
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                answers
            })
        }
    )

    if(!response.ok){

        const error = await response.json()

        throw new Error(error.detail || "Failed to evaluate answers")
    }

    return await response.json()
}

