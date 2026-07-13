import { useState } from "react";
import { uploadPDF } from "../services/api";

function UploadSection({ onUpload }){
    
    const [file, setFile] = useState(null)
    
    function handleFileChange(event){
        
        setFile(event.target.files[0])

    }

    async function handleUpload(){
        
        if(!file){
            return
        }

        await uploadPDF(file)

        setFile(null)

        onUpload()
    }

    return (
        
        <div className="upload-section">
            
            <input 
                type="file" 
                accept=".pdf" 
                onChange={handleFileChange} />

            <button onClick={handleUpload}> Upload </button>

        </div>
    );
}

export default UploadSection;
