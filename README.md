# 🏋️ Gymbot AI — Streamlit Edition

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Gemini API](https://img.shields.io/badge/Google_Gemini-8E75B2?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

> **AI-powered fitness chatbot built with Streamlit and Google Gemini API — get personalized workout plans, nutrition advice, and fitness guidance through natural conversation.**

---

## 📌 What It Does

Gymbot AI is an intelligent fitness assistant that uses **Google's Gemini generative AI** to provide:

- 💪 **Personalized workout plans** based on your goals, fitness level, and equipment
- 🥗 **Nutrition & diet guidance** tailored to your body type and objectives
- 💬 **Natural conversation** — ask fitness questions like you're chatting with a personal trainer
- 🌗 **Adaptive UI** — automatic light/dark mode with custom-designed themes (Silver & Teal / Midnight Slate & Cyan)

---

## 🏗️ Architecture

```text
┌──────────┐      ┌───────────────┐      ┌──────────────────┐      ┌──────────┐
│   User   │ ───▶ │   Streamlit   │ ───▶ │  Google Gemini   │ ───▶ │ AI Reply │
│  (Chat)  │      │   Frontend    │      │  Generative AI   │      │  (Text)  │
└──────────┘      └───────────────┘      └──────────────────┘      └──────────┘
```

---

## 🗂️ Project Structure

```plaintext
gymbot-streamlit/
├── .devcontainer/       # Dev container config for cloud IDEs
├── app.py               # Main application — Streamlit UI + Gemini API integration
├── requirements.txt     # Python dependencies
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.x
- A [Google Gemini API key](https://aistudio.google.com/app/apikey)

### 1. Clone the Repository
```bash
git clone https://github.com/MohammadZishanAlam/gymbot-streamlit.git
cd gymbot-streamlit
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Set Up API Key
Create a `.env` file in the project root:
```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

### 4. Run the App
```bash
streamlit run app.py
```
Open your browser at `http://localhost:8501` and start chatting!

---

## 🛠️ Tech Stack

| Component | Technology |
| :--- | :--- |
| **Frontend** | Streamlit (with custom CSS themes) |
| **AI Engine** | Google Gemini Generative AI |
| **Language** | Python 3.x |
| **Config** | python-dotenv |

---

## 🔗 Related Project

👉 **[Gym-bot (Full-Stack Version)](https://github.com/MohammadZishanAlam/Gym-bot)** — The full-stack version with separate backend & frontend, deployed on Vercel at [gym-bot-mocha.vercel.app](https://gym-bot-mocha.vercel.app)

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

## 👤 Author

Developed by **[Mohammad Zishan Alam](https://github.com/MohammadZishanAlam)**
