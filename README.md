# EduMCP — Context-Aware AI Tutor with Model Context Protocol

![EduMCP Logo](https://img.shields.io/badge/EduMCP-AI%20Tutor-blue) ![Python](https://img.shields.io/badge/Python-3.8+-green) ![Flask](https://img.shields.io/badge/Flask-2.2+-orange) ![OpenAI](https://img.shields.io/badge/OpenAI-GPT--3.5-purple)

EduMCP is a modern EdTech platform that combines **Large Language Models (LLMs)**, **live web context**, and the **Model Context Protocol (MCP)** to deliver personalized, context-aware tutoring experiences for students.

---

## 🚀 Features

- **🤖 AI-Powered Explanations**: Uses OpenAI GPT-3.5 to generate clear, educational responses
- **🌐 Live Context Fetching**: Retrieves up-to-date information from Wikipedia API
- **📊 Progress Tracking**: Monitors what each student has learned over time  
- **🧪 Interactive Quizzes**: Generates thought-provoking questions to test understanding
- **🎯 MCP Architecture**: Modular tool system for extensible AI capabilities
- **📱 Responsive Design**: Clean, mobile-friendly interface built with Tailwind CSS

---

## 🏗️ Project Architecture

```
edumcp/
├── backend/                    # Flask API server
│   ├── app.py                 # Main Flask application
│   ├── requirements.txt       # Python dependencies
│   ├── .env.example          # Environment variables template
│   ├── mcp_resources/        # Model Context Protocol tools
│   │   ├── schema.json       # MCP tool definitions
│   │   └── tools/            # Individual MCP tools
│   │       ├── content_fetcher.py    # Wikipedia API integration
│   │       ├── progress_tracker.py   # Student progress management
│   │       └── quiz_generator.py     # Quiz question generation
│   ├── agents/               # AI agent components
│   │   └── tutor_agent.py    # Main GPT-powered tutor
│   └── database/             # Data storage
│       └── student_data.json # Student progress (JSON for simplicity)
├── frontend/                 # Client-side application
│   ├── index.html           # Main HTML interface
│   ├── app.js              # JavaScript application logic
│   └── style.css           # Custom CSS styles
├── README.md               # This file
└── .gitignore             # Git ignore rules
```

---

## ⚡ Quick Start

### Prerequisites

- **Python 3.8+** installed on your system
- **OpenAI API Key** ([Get one here](https://platform.openai.com/api-keys))
- **Internet connection** for Wikipedia API calls

### 1. Clone & Setup Backend

```bash
# Navigate to the project directory
cd edumcp/backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your OpenAI API key:
# OPENAI_API_KEY=sk-your-actual-api-key-here
```

### 2. Start the Backend

```bash
python app.py
```

The backend will start at `http://localhost:5000`

### 3. Launch Frontend

Simply open `frontend/index.html` in your web browser. No build process required!

---

## 🎯 How It Works

### The Learning Flow

1. **Student asks a question** like "What is machine learning?"
2. **Content fetcher** retrieves relevant Wikipedia summary
3. **AI tutor agent** generates personalized explanation using GPT-3.5
4. **Progress tracker** records the learned topic for the student
5. **Quiz generator** creates a follow-up question to test understanding
6. **Results displayed** with both the explanation and quiz question

### Model Context Protocol (MCP) Integration

EduMCP implements MCP principles through:

- **Tool Schema** (`mcp_resources/schema.json`): Defines available tools and their interfaces
- **Modular Tools** (`mcp_resources/tools/`): Independent modules that can be called by the LLM
- **Agent Orchestration** (`agents/tutor_agent.py`): Coordinates tool usage and LLM interactions

```json
{
  "tools": [
    {
      "name": "content_fetcher",
      "description": "Fetches topic summaries from Wikipedia",
      "input": "topic",
      "output": "extract"
    }
  ]
}
```

---

## 🛠️ API Reference

### POST `/api/ask`

Ask the AI tutor a question.

**Request Body:**
```json
{
  "question": "What is photosynthesis?",
  "student_id": "student001"
}
```

**Response:**
```json
{
  "answer": "Photosynthesis is the process by which...",
  "quiz_question": "Can you give an example of photosynthesis in real life?"
}
```

---

## 🔧 Configuration

### Environment Variables

Create `backend/.env` with:

```env
OPENAI_API_KEY=sk-your-api-key-here
```

### Customizing the Experience

- **Modify prompts**: Edit `agents/tutor_agent.py` to change how the AI responds
- **Add new tools**: Create modules in `mcp_resources/tools/` and update `schema.json`
- **Change UI**: Customize `frontend/` files for different styling or functionality
- **Switch models**: Update the OpenAI model in `tutor_agent.py` (e.g., to GPT-4)

---

## 📊 Student Progress Example

```json
{
  "student001": {
    "topics_learned": [
      "Machine Learning", 
      "Photosynthesis", 
      "Newton's Laws"
    ]
  },
  "student002": {
    "topics_learned": [
      "World War 2",
      "Quantum Physics"
    ]
  }
}
```

---

## 🚀 Future Enhancements

### Phase 2: Enhanced Learning
- **📚 RAG Pipeline**: Replace Wikipedia with vector database (Chroma/FAISS) for deeper context
- **🎤 Voice Interface**: Integrate OpenAI Whisper for speech-to-text tutoring
- **📈 Learning Analytics**: Track question difficulty, response time, comprehension scores
- **🎯 Adaptive Difficulty**: Adjust explanations based on student's learning history

### Phase 3: Advanced Features
- **👥 Multi-User Support**: Real database (PostgreSQL/MongoDB) for scalability
- **📝 Assignment System**: Create and grade homework automatically
- **🎨 Visual Learning**: Generate diagrams and illustrations for complex topics
- **🌍 Multi-Language**: Support tutoring in different languages

### Phase 4: Integration & Deployment
- **🔗 LMS Integration**: Connect with Canvas, Moodle, Blackboard
- **☁️ Cloud Deployment**: Docker containers, AWS/Azure deployment
- **📱 Mobile App**: React Native or Flutter mobile client
- **🔐 Authentication**: User accounts, progress synchronization

---

## 🧪 Testing the System

### Example Questions to Try:

- "What is photosynthesis?"
- "Explain Newton's laws of motion"
- "How does machine learning work?"
- "What causes climate change?"
- "Explain the water cycle"

### Troubleshooting

**Backend won't start:**
- Check Python version: `python --version`
- Ensure virtual environment is activated
- Verify all dependencies installed: `pip list`

**API calls failing:**
- Verify OpenAI API key in `.env` file
- Check internet connection for Wikipedia API
- Look at backend terminal for error messages

**Frontend not connecting:**
- Ensure backend is running on `http://localhost:5000`
- Check browser console for errors
- Try refreshing the page

---

## 📚 Technical Details

### Dependencies

**Backend:**
- **Flask 2.2.5**: Web framework for API endpoints
- **Flask-CORS 4.0.0**: Cross-origin request handling
- **OpenAI 1.2.4**: GPT API integration
- **Requests 2.31.0**: HTTP requests for Wikipedia API
- **python-dotenv 1.0.0**: Environment variable management

**Frontend:**
- **Vanilla JavaScript**: No framework dependencies
- **Tailwind CSS**: Utility-first CSS framework (via CDN)
- **Modern Browser APIs**: Fetch API for HTTP requests

### Performance Considerations

- **API Rate Limits**: OpenAI and Wikipedia APIs have rate limits
- **Caching**: Consider implementing response caching for common questions
- **Error Handling**: Robust error handling for network failures
- **Scalability**: JSON database suitable for development, not production scale

---

## 🤝 Contributing

We welcome contributions! Here's how to get started:

1. **Fork the repository**
2. **Create feature branch**: `git checkout -b feature/amazing-feature`
3. **Make changes and test thoroughly**
4. **Commit changes**: `git commit -m 'Add amazing feature'`
5. **Push to branch**: `git push origin feature/amazing-feature`
6. **Create Pull Request**

### Areas for Contribution:
- Additional MCP tools (calculator, translator, etc.)
- UI/UX improvements
- Better error handling
- Performance optimizations
- Documentation improvements

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **OpenAI** for GPT API access
- **Wikipedia** for educational content API
- **Tailwind CSS** for beautiful, responsive styling
- **Flask** for simple, powerful web framework
- **MCP Community** for protocol inspiration

---

## 📞 Support

Having issues? Here's how to get help:

1. **Check the [Troubleshooting](#-testing-the-system) section**
2. **Review error logs** in your terminal
3. **Create an issue** on GitHub with:
   - Your operating system
   - Python version
   - Error messages
   - Steps to reproduce

---

**Happy Learning with EduMCP! 🎓✨**

*Built with ❤️ for educators and students everywhere*
