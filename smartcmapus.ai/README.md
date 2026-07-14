# Smart Campus AI 🎓🧠

Smart Campus AI is a production-ready, futuristic dashboard and AI assistant tailored for university environments. Built entirely using **Streamlit** and **Python**, this application features a sleek dark-theme glassmorphism interface, interactive Plotly data visualizations, secure role-based session authentication, and an LLM-powered chatbot with domain-specific campus knowledge fallback mechanisms.

---

## 🌟 Features

- 🔐 **Secure Role-Based Authentication**: Custom implementation using bcrypt password hashing. Support for Student, Faculty, and Admin roles.
- 📊 **Dynamic Glassmorphic Dashboard**: Microsoft Copilot-style landing page containing stats cards, notices, event calendars, and interactive quick actions.
- 💬 **Smart AI Assistant**: ChatGPT-style conversational assistant. Incorporates university context (e.g., timetables, announcements) to provide relevant answers. Works with OpenAI, Google Gemini, Anthropic, Groq, or falls back to a deterministic rule-based chatbot.
- 📈 **Interactive Plotly Visualizations**: Beautiful, dark-themed charts displaying:
  - Monthly attendance trends by department.
  - Student and Faculty distributions.
  - Course performance analytics.
- 📅 **Interactive Timetables & Notices**: Categorized notice boards with posting rights for Faculty/Admin, and filterable schedules for classes.
- 📝 **Attendance Management**: Student log history viewer and an interactive portal for faculty to record course attendance.
- ⚙️ **User Settings**: Change passwords, customize accents, and upload custom profile pictures (processed via PIL).

---

## 📂 Project Structure

```
Smart-Campus-AI/
│
├── app.py                  # App entrypoint and page router
├── requirements.txt        # Package dependencies
├── .env                    # Local environment variables
├── .env.example            # Environment variables template
├── README.md               # Project documentation
├── users.json              # Credentials file-based JSON DB
│
├── data/
│   └── campus_data.json    # College records file-based JSON DB
│
├── assets/
│   ├── logo.png            # Application logo
│   ├── background.jpg      # Portal background
│   └── styles.css          # Glassmorphic futuristic CSS theme
│
├── pages/
│   ├── Login.py            # User authentication logic
│   ├── Register.py         # Account creation page
│   ├── Dashboard.py        # Landing dashboard page
│   ├── AI_Assistant.py     # AI Chatbot interface
│   ├── Attendance.py       # Role-based attendance logger
│   ├── Timetable.py        # College timetable views
│   ├── Notices.py          # Campus bulletin board
│   ├── Analytics.py        # Plotly chart explorer
│   └── Settings.py         # User settings and profile updates
│
├── utils/
│   ├── auth.py             # Encryption & user management
│   ├── database.py         # File input/output handlers
│   ├── helpers.py          # Sanitization & HTML injectors
│   ├── charts.py           # Plotly chart builders
│   └── ai.py               # Unified LLM provider chain
│
└── config/
    └── config.py           # Config loader & environment parser
```

---

## 🚀 Installation & Local Development

### 1. Clone the repository and navigate inside
```bash
git clone <repository_url>
cd Smart-Campus-AI
```

### 2. Create a Virtual Environment
**On Windows (Command Prompt / PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\activate
```
**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```
Open `.env` and configure your API keys (optional but recommended for AI features):
- `OPENAI_API_KEY`, `GEMINI_API_KEY`, `GROQ_API_KEY`, or `ANTHROPIC_API_KEY`.
- Update `SECRET_KEY` for session tracking.

### 5. Run the Application
```bash
streamlit run app.py
```

---

## 🔑 Demo Credentials

To test the application immediately, the database auto-populates with these accounts:

| Role | Username | Password |
| :--- | :--- | :--- |
| **Student** | `student@smartcampus.edu` | `student123` |
| **Faculty** | `faculty@smartcampus.edu` | `faculty123` |
| **Admin** | `admin@smartcampus.edu` | `admin123` |

---

## ☁️ Deployment instructions

### Streamlit Community Cloud
1. Push your repository to GitHub.
2. Visit [Streamlit Share](https://share.streamlit.io/) and select your repo.
3. Under **Advanced Settings**, paste the contents of your `.env` file into the **Secrets** section.
4. Set the main file path to `app.py` and click **Deploy**.

### Render / Railway
The repository contains all required project configs and standard files, meaning it can be directly linked to Render or Railway via a Dockerfile or standard Python buildpack (`streamlit run app.py` command). Use the dashboard environment variable tools to configure API keys.
