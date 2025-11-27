VisionEase is an accessibility-focused multi-agent AI system designed to make reading easier for:
Visually impaired users
Dyslexic students
Elderly individuals
Anyone needing simplified or summarized content
The system provides:
✔ Image-to-text reading
✔ Dyslexia-friendly text simplification
✔ Clear, short summarization
✔ Clean, modern UI
✔ Voice-first capability (optional expansion)
🚀 Key Features
🔍 1. Image to Text (OCR)
Upload any image → Extract text using Tesseract OCR.
🧠 2. Simplify Text
Converts complex text into:
Simple language
Short sentences
Dyslexia-friendly output
📘 3. Summarize Text
Summaries long documents into short, clear explanations.
🎨 4. Modern & Accessible UI
Glassmorphism
High contrast
Large buttons
Smooth animations
🌐 5. FastAPI Backend
Clean, modular Python backend with structured agents.
🛠 TechStack
Frontend
HTML5
CSS3 (Glassmorphism UI)
Vanilla JavaScript
Backend
FastAPI
Python
Tesseract OCR
OpenAI API
AI Agents
OCR Agent
Simplification Agent
Summarization Agent
Orchestrator Agent
📁 Project Structure
visionease/
│
├── app/
│   ├── main.py
│   ├── config.py
│   ├── agents/
│   │   ├── ocr_agent.py
│   │   ├── simplify_agent.py
│   │   ├── summarize_agent.py
│   │   └── orchestrator.py
│   ├── routes/
│   │   ├── ocr_routes.py
│   │   ├── text_routes.py
│   │   └── health.py
│   └── schemas/
│       └── text_schemas.py
│
├── frontend/
│   └── index.html
│
├── requirements.txt
└── .gitignore
⚙️ Installation & Setup
1. Clone the Repository
git clone https://github.com/YOUR-USERNAME/visionease.git
cd visionease
2. Create & Activate Virtual Environment
python -m venv venv
venv\Scripts\activate
(Use .venv depending on how you created it.)
3. Install Dependencies
pip install -r requirements.txt
4. Install Tesseract OCR
Windows (recommended):
Download: https://github.com/UB-Mannheim/tesseract/wiki
Add inside ocr_agent.py:
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
5. Add Your API Key
Create .env:
OPENAI_API_KEY=your-key-here
6. Run the Backend
uvicorn app.main:app --reload
Backend now runs on:
http://127.0.0.1:8000
7. Run the Frontend
Open this file in browser:
frontend/index.html
You now have the full VisionEase UI.

🧩 Future Enhancements
Voice output (Text-to-Speech)
Voice commands
Camera-based real-time OCR
PDF upload support
Multi-language support (Hindi, Gujarati, Tamil, etc.)
User login + reading history
React/Tailwind frontend version

🤝 Contributing
Pull requests are welcome!
For major changes, please open an issue first.

📄 License
This project is open-source under the MIT License.
