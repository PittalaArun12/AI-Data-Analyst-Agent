# 🤖 AI Data Analyst Agent

An AI-powered Data Analyst Agent that allows users to analyze CSV datasets using natural language questions. It automatically generates Python Pandas code, executes the analysis, and displays results with charts and code.

## 🚀 Project Overview

The AI Data Analyst Agent simplifies data analysis by allowing users to ask business questions in plain English without writing SQL or Python manually.

## ✨ Key Features

- Upload and analyze CSV datasets.
- Ask questions using natural language.
- Generate Python Pandas code using an LLM.
- Execute code with safety checks.
- Display analytical results and visualizations.
- Automatic error handling with up to 3 attempts.
- Interactive Streamlit interface.

## 🛠️ Technologies Used

- Python
- Pandas
- Streamlit
- Google Gemini API
- Matplotlib
- LLM Integration
- Pytest

## 🔄 Project Workflow

```mermaid
flowchart TD
    A[Upload CSV Dataset] --> B[Ask Question in Plain English]
    B --> C[AI Agent Receives Dataset Information]
    C --> D[LLM Generates Pandas Code]
    D --> E[Safety Validation]
    E --> F{Code Valid?}
    F -->|No| G[Return Error to LLM]
    G --> D
    F -->|Yes| H[Execute Code]
    H --> I[Generate Results]
    I --> J[Display Charts and Code]
```

## 🏗️ System Architecture

```mermaid
flowchart LR
    A[User] --> B[Streamlit App]
    B --> C[Agent.py]
    C --> D[Google Gemini API]
    D --> E[Generated Pandas Code]
    E --> F[Safety.py]
    F --> G[Execution Engine]
    G --> H[Results and Charts]
```

## 📊 Analysis & Visualizations

The project supports analytical questions such as:

- Which city generated the highest total sales?
- What are the monthly sales trends?
- Which product sells the most units?

**Supported visualizations:**
- Bar Charts
- Line Charts
- Sales Comparison Charts
- Trend Analysis Charts

## 📂 Project Structure

```text
AI-Data-Analyst-Agent/
│
├── app.py
├── agent.py
├── safety.py
├── requirements.txt
├── .env.example
├── README.md
└── tests/
```

## ⚙️ Installation & Execution

```bash
# Clone repository
git clone YOUR_GITHUB_REPOSITORY_URL

# Install dependencies
pip install -r requirements.txt

# Configure API key in .env

# Run application
streamlit run app.py
```

## 🧪 Testing

```bash
python -m pytest
```

## ⚠️ Limitations

- Code validation is not a complete security sandbox.
- Avoid uploading confidential or private datasets.
- AI-generated results should be verified for accuracy.
- Sample data is randomly generated.

## 🔮 Future Enhancements

- Docker-based secure execution.
- Chat history and conversation memory.
- Excel file support.
- Improved analytical accuracy testing.

## 👨‍💻 Author

**Sai Arun Pittala**

Aspiring Data Analyst | Python | SQL | Power BI | Machine Learning

---

⭐ If you find this project useful, don't forget to star the repository!
