# Homework Assistant Chatbot
## About the project
---
A RAG based homework assistant chatbot built using FASTAPI, React, LangChain and ChromaDB which gives the users the facility to upload any types of pdf , explain topics present in them, make quizes with answers and give feedback and also make exams containing 4 sections having mcq, true and false, fill in the blanks and theory questions. Multiple PDFs file can be uploaded and deleted also. 


**Features**
- Upload PDF study material
- Ask questions based on uploaded PDFs
- Retrieval-Augmented Generation (RAG) using ChromaDB
- Generate quizzes from study material
- Generate tests with MCQs, True/False, Fill in the Blanks, and Theory questions
- Evaluate submitted quiz answers
- View uploaded PDFs
- Delete uploaded PDFs
- Conversation history during the current session

## Installation
---
**Prerequisites**
- Python 3.10 or above
- Conda (Anaconda or Miniconda)
- Node.js (v18 or above)
- npm
- Git

**Steps**
1. Clone the repository
```bash
    git clone https://github.com/your-username/homework-assistant-chatbot.git

    cd homework-assistant-chatbot
```
** Backend Setup
1. **Navigate to the backend folder**

```bash
cd backend
```

2. **Create the conda environment**

```bash
conda env create -f environment.yaml
```

3. **Activate the environment**

```bash
conda activate homework_assistant
```

4. **Run the FastAPI server**

```bash
uvicorn main:app --reload
```

The backend server will be available at:

```
http://localhost:8000
```

FastAPI Documentation:

```
http://localhost:8000/docs
```

**Frontend Setup**
1. **Open a new terminal**

2. **Navigate to the frontend folder**

```bash
cd frontend
```

3. **Install the required dependencies**

```bash
npm install
```

4. **Start the React development server**

```bash
npm run dev
```

The frontend will be available at:

```
http://localhost:5173
```

## Tech Stack and Project Structure 
---
**Stack used**
**Backend**
- Python
- FastAPI
- LangChain
- ChromaDB
- Sentence Transformers
- PyPDF
- Recursive Character Text Splitter

**Frontend**
- React
- JavaScript
- CSS
- Fetch API

**PROJECT Structure**
```text
Homework-Assistant/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── ingest.py
│   ├── query.py
│   ├── prompts.py
│   ├── utils.py
│   ├── schemas.py
│   ├── history.py
│   ├── evaluation.py
│   ├── data/
│   └── chroma_db/
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── main.jsx
│   └── package.json
│
└── README.md
```

## Working of frontend and backend
---
**Flow of project**
- Upload one or more PDF files.
- PDFs are loaded and split into smaller text chunks.
- Embeddings are generated for each chunk.
- Embeddings are stored in ChromaDB.
- When a question is asked:
   - Relevant chunks are retrieved.
   - Retrieved context is passed to the LLM.
   - The chatbot generates an answer based on the retrieved content.
- Users can also generate quizzes and evaluate their answers.
- Users can generate test also having 4 sections - mcq, fill in the blanks, true and false and theory questions.

**API Endpoints**
| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | API status |
| POST | `/upload` | Upload a PDF |
| GET | `/pdfs` | List uploaded PDFs |
| DELETE | `/pdfs/{filename}` | Delete a PDF |
| POST | `/chat` | Ask questions / Generate quizzes |
| POST | `/evaluate` | Evaluate quiz answers |
| GET | `/history` | View conversation history |
| DELETE | `/history` | Clear conversation history |

## Application
---
<img src="https://github.com/syssoni/homework-assistant-chatbot/blob/main/application/site_1.png" alt="Web application" width="70%">
<img src="https://github.com/syssoni/homework-assistant-chatbot/blob/main/application/site-2.png" alt="Web application" width="70%">
<img src="https://github.com/syssoni/homework-assistant-chatbot/blob/main/application/site-3.png" alt="Web application" width="70%">
<img src="https://github.com/syssoni/homework-assistant-chatbot/blob/main/application/site-4.pn" alt="Web application" width="70%">
<img src="https://github.com/syssoni/homework-assistant-chatbot/blob/main/application/site-5.pn" alt="Web application" width="70%">
<img src="https://github.com/syssoni/homework-assistant-chatbot/blob/main/application/site-6.pn" alt="Web application" width="70%">
<img src="https://github.com/syssoni/homework-assistant-chatbot/blob/main/application/site-7.pn" alt="Web application" width="70%">
<img src="https://github.com/syssoni/homework-assistant-chatbot/blob/main/application/fastapi-1.png" alt="Web application" width="70%">
<img src="https://github.com/syssoni/homework-assistant-chatbot/blob/main/application/fastapi-2.png" alt="Web application" width="70%">