# AI Customer Feedback Analyzer

A Flask web application that analyzes customer feedback using a **local LLM (Mistral via Ollama)** and presents business insights through a minimalist dark dashboard.

## Screenshots

### Submit Feedback
![Submit Page](screenshots/submit.png)

### Analysis Result
![Analysis Result](screenshots/result.png)

### Analytics Dashboard
![Dashboard](screenshots/dashboard.png)

### Feedback History
![History](screenshots/history.png)

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Flask, Flask-SQLAlchemy |
| AI Model | Mistral 7B via Ollama |
| Database | SQLite |
| Frontend | HTML, CSS, Chart.js |
| Font | Inter (Google Fonts) |

## Setup

```bash
# 1. Create conda environment
conda create -n feedback-analyzer python=3.11 -y
conda activate feedback-analyzer

# 2. Install dependencies
pip install -r requirements.txt

# 3. Pull LLM model
ollama pull mistral

# 4. Start Ollama (in one terminal)
ollama serve

# 5. Run the app (in another terminal)
python app.py
```

Open **http://localhost:5000** in your browser.

## Features

- **AI-Powered Analysis** — Sentiment, issue type, priority, summary, and recommended action
- **Local LLM** — All inference runs locally via Ollama (privacy-first, offline-capable)
- **Analytics Dashboard** — Sentiment distribution, issue categories, priority breakdown (Chart.js)
- **Feedback History** — Searchable table of all past analyses
- **Minimalist UI** — Black theme following HCI design principles (Fitts's Law, Miller's Law, Gestalt, WCAG AA)

## Project Structure

```
Feedback-Analyzer/
├── app.py               # Flask routes
├── config.py            # Configuration
├── models.py            # SQLAlchemy models
├── preprocessing.py     # Text cleaning
├── llm_engine.py        # Ollama LLM integration
├── requirements.txt     # Dependencies
├── static/
│   ├── css/style.css    # Minimalist dark theme
│   └── js/dashboard.js  # Chart.js analytics
├── templates/
│   ├── base.html        # Base layout
│   ├── index.html       # Submit + results
│   ├── dashboard.html   # Analytics
│   └── history.html     # Feedback history
└── screenshots/         # App screenshots
```

## Made by Lohith
