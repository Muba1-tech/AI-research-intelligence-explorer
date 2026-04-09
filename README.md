# 🚀 AI Research Intelligence Explorer

A powerful Streamlit-based web application that helps researchers and students explore, analyze, and summarize academic papers from arXiv using AI-powered tools.

## ✨ Features

### 🔍 **Paper Discovery**
- Fetch research papers from arXiv based on topic queries
- Configurable number of results (5-200 papers)
- Real-time display of paper metadata (title, authors, publication date)

### 📝 **AI-Powered Summarization**
- Generate simple, easy-to-understand summaries of complex research papers
- Powered by Ollama with DeepSeek model
- One-click summarization for any paper in your collection

### 🧠 **Semantic Search**
- Advanced vector-based search using sentence transformers
- Find relevant papers by searching within content, not just keywords
- Powered by FAISS for fast similarity matching

### 📄 **PDF Report Generation**
- Export your paper collection to professional PDF reports
- Includes titles, authors, publication dates, and summaries
- Perfect for literature reviews and research documentation

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **Vector Database**: FAISS (Facebook AI Similarity Search)
- **Embeddings**: Sentence Transformers (all-MiniLM-L6-v2)
- **LLM Integration**: Ollama with DeepSeek model
- **Paper Source**: arXiv API
- **PDF Generation**: FPDF

## 📋 Prerequisites

- Python 3.8 or higher
- Ollama installed and running locally
- Stable internet connection for downloading models and fetching papers

## 🚀 Installation

1. **Clone or download this repository**

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Set up Ollama**:
   - Install Ollama from [ollama.ai](https://ollama.ai)
   - Pull the DeepSeek model:
```bash
ollama pull deepseek
```
   - Start Ollama server (usually runs automatically on `http://localhost:11434`)

4. **Run the application**:
```bash
streamlit run app.py
```

5. **Access the app**:
   - Open your browser and navigate to `http://localhost:8501`

## 📖 Usage Guide

### 1. Fetch Papers
- Enter your research topic in the "Enter Topic" field
- Adjust the number of papers you want to fetch (default: 20)
- Click "Fetch Papers" to retrieve papers from arXiv

### 2. Explore Papers
- Browse through the fetched papers with titles, authors, and publication dates
- Click "Summarize" on any paper to generate an AI-powered summary

### 3. Semantic Search
- Use the "Search inside papers" feature to find relevant content
- Enter search terms and click "Search" to find matching papers
- Results are ranked by semantic similarity, not just keyword matching

### 4. Generate Reports
- Click "Download Report" to export your paper collection as a PDF
- The report includes all paper metadata and summaries

## 🏗️ Project Structure

```
mini-version/
├── app.py                 # Main Streamlit application
├── fetcher.py            # arXiv API integration
├── vector_store.py       # Vector database and semantic search
├── llm_engine.py         # Ollama integration for summarization
├── report_generator.py   # PDF report generation
└── requirements.txt      # Python dependencies
```

## 🔧 Configuration

### Ollama Setup
The application expects Ollama to be running on `http://localhost:11434`. If you need to change this, modify the `OLLAMA_URL` constant in `llm_engine.py`.

### Model Selection
- **Embeddings**: Currently uses `all-MiniLM-L6-v2` (384 dimensions)
- **Summarization**: Uses DeepSeek model via Ollama

To change models, modify the respective files:
- `vector_store.py`: Change the model name in `SentenceTransformer()`
- `llm_engine.py`: Change the model name in the API request

## 🐛 Troubleshooting

### Common Issues

1. **"Could not connect to Ollama"**
   - Ensure Ollama is installed and running
   - Check that the DeepSeek model is pulled: `ollama pull deepseek`
   - Verify Ollama is accessible at `http://localhost:11434`

2. **"No papers found"**
   - Try a different search query
   - Check your internet connection
   - Verify arXiv API is accessible

3. **Import Errors**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version (3.8+ required)

4. **Memory Issues**
   - Reduce the number of papers fetched at once
   - Close other memory-intensive applications

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **arXiv** for providing free access to research papers
- **Hugging Face** for sentence-transformers and model hosting
- **Ollama** for easy local LLM deployment
- **Streamlit** for the amazing web app framework
- **FAISS** for efficient similarity search

## 📞 Support

For issues, questions, or suggestions, please open an issue in the repository.

---

**Built with ❤️ for researchers and students**