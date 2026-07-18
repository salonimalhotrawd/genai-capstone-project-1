# 🤖 Multi-LLM Chatbot

A production-style AI chatbot built with **Python** and **Streamlit** that integrates multiple Large Language Models (LLMs) through a unified interface.

The application supports:

- OpenAI GPT
- Google Gemini
- Anthropic Claude

By simply changing the provider in the configuration file, you can switch between different AI models without modifying the application code.

---

## 🚀 Features

- 🤖 Multi-LLM Support
  - OpenAI
  - Google Gemini
  - Anthropic Claude
- 💬 ChatGPT-style user interface
- 🧠 Conversation memory using Streamlit Session State
- ⚙️ Configurable model settings
- 🔐 API keys managed using `.env`
- 🔄 Reset conversation
- 🏗️ Clean modular architecture
- 📦 Easy to extend with new providers

---

# 📂 Project Structure

```text
multi-llm-chatbot/
│
├── app.py                 # Streamlit User Interface
├── llm_provider.py        # LLM Router & Provider Implementations
├── config.json           # Model Configuration
├── .env                  # API Keys
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 🛠️ Tech Stack

- Python
- Streamlit
- OpenAI SDK
- Google GenAI SDK
- Anthropic SDK
- python-dotenv

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/your-username/multi-llm-chatbot.git

cd multi-llm-chatbot
```

## Create Virtual Environment

### Windows

```bash
python -m venv myenv

myenv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv myenv

source myenv/bin/activate
```

## Install Dependencies

```bash
python -m pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file.

```env
OPENAI_API_KEY=your_openai_api_key

GOOGLE_API_KEY=your_google_api_key

ANTHROPIC_API_KEY=your_anthropic_api_key
```

---

# ⚙️ Configuration

Configure the active provider in **config.json**

```json
{
  "provider": "openai",

  "openai": {
    "model": "gpt-4o-mini",
    "temperature": 0.7,
    "top_p": 0.9,
    "max_tokens": 500
  },

  "gemini": {
    "model": "gemini-2.5-flash",
    "temperature": 0.7,
    "top_p": 0.9,
    "max_tokens": 500
  },

  "anthropic": {
    "model": "claude-sonnet-4",
    "temperature": 0.7,
    "top_p": 0.9,
    "max_tokens": 500
  }
}
```

To switch providers, simply update:

```json
"provider": "openai"
```

to

```json
"provider": "gemini"
```

or

```json
"provider": "anthropic"
```

No code changes are required.

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

Open the application in your browser:

```
http://localhost:8501
```

---

# 🏗️ Application Flow

```text
                  User
                    │
                    ▼
          Streamlit Chat Interface
                    │
                    ▼
         st.session_state["history"]
                    │
                    ▼
               run_llm()
                    │
      ┌─────────────┼─────────────┐
      ▼             ▼             ▼
  OpenAI        Gemini      Anthropic
      │             │             │
      └─────────────┼─────────────┘
                    ▼
            Generate Response
                    │
                    ▼
      Update Conversation History
                    │
                    ▼
          Display Assistant Reply
```

---

# 🧠 Conversation Memory

The chatbot maintains context using **Streamlit Session State**.

```python
st.session_state["history"]
```

Every conversation stores:

- User messages
- Assistant responses

Whenever a new question is asked, the **entire conversation history** is sent to the selected LLM.

Example:

```python
[
    {
        "role": "user",
        "content": "My name is Saloni."
    },
    {
        "role": "assistant",
        "content": "Nice to meet you, Saloni!"
    },
    {
        "role": "user",
        "content": "What is my name?"
    }
]
```

This enables the model to answer context-aware questions.

> **Note:** The LLM does **not** permanently remember previous API calls. The application preserves the conversation in `st.session_state`, and the complete history is sent with each request so the model has the necessary context.

---

# 🧩 Architecture

```text
                app.py
                   │
                   ▼
          User enters prompt
                   │
                   ▼
      Store message in Session State
                   │
                   ▼
               run_llm()
                   │
         Select Active Provider
                   │
     ┌─────────┬─────────┬─────────┐
     ▼         ▼         ▼
 OpenAI     Gemini   Anthropic
     │         │         │
     └─────────┴─────────┘
               │
               ▼
      Generate AI Response
               │
               ▼
 Store Assistant Response
               │
               ▼
      Display Conversation
```

---

# 📚 Concepts Covered

- Generative AI
- Large Language Models (LLMs)
- Prompt Engineering
- Multi-Provider AI Integration
- OpenAI Chat Completions API
- Google Gemini API
- Anthropic Messages API
- Streamlit
- Session State
- Environment Variables
- Configuration Management
- Modular Python Development

---

# 🔮 Future Enhancements

- 🌊 Streaming responses
- 📄 Export chat history
- 📋 Copy response button
- 🎤 Voice input
- 📎 File upload support
- 🧠 Retrieval-Augmented Generation (RAG)
- 💾 Database-backed chat history
- 🌐 Web search integration
- 🖼️ Image generation support
- 👤 User authentication

---

# 📸 Demo

Add screenshots or GIFs here.

```
assets/
├── home.png
├── chat.png
└── demo.gif
```

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Push the branch
5. Open a Pull Request

---

# 📄 License

This project is licensed under the **MIT License**.

---

# 👩‍💻 Author

**Saloni Malhotra**

- GitHub: https://github.com/salonimalhotrawd
- LinkedIn: https://www.linkedin.com/in/salonimalhotra/

---

⭐ If you found this project helpful, consider giving the repository a star.
