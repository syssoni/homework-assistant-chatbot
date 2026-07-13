import { useState } from "react"
import { deletePDF } from "../services/api"

function PDFList({
    pdfs,
    onDelete
}){

    const [deleting, setDeleting] = useState(null)

    async function handleDelete(filename){

        try {

            setDeleting(filename)

            await deletePDF(filename)

            await onDelete()
        }

        finally {

            setDeleting(null)

        }

    }

    return (

        <div className="pdf-list">

            <h2>Uploaded PDFs</h2>

            {
                pdfs.length === 0 ? (
                    <p>No PDFs uploaded. </p>
                ) : (
                pdfs.map((pdf, index) => (
                    
                    <div key={index} className="pdf-item">
                        <span>{pdf}</span>
                        <button
                                onClick={() => handleDelete(pdf)}
                                disabled={deleting === pdf}>
                        {
                                deleting === pdf ? "Deleting..." : "Delete"
                        }
                        </button>
                    </div>
                ))
            )
        }
        </div>
    )
}

export default PDFList