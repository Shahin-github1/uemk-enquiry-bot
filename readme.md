# UEMK Enquiry Bot – UEM Kolkata Information Chatbot

This repository contains the **UEM Kolkata Enquiry Chatbot**, a project that answers common questions about **University of Engineering & Management, Kolkata (UEMK)**.

The system is built as a **full-stack mini-project**:

- A **Flask backend** with a simple machine learning model (NLTK + scikit-learn) that classifies user queries into categories and returns predefined, well-structured answers.
- A **modern frontend** (HTML, CSS, JavaScript) featuring:
  - Clean chat UI
  - Dark mode toggle
  - Voice input using the Web Speech API
  - Real-time interaction with the Flask backend

---

## ✨ Features

### 🔙 Backend (Flask + ML)

- REST API endpoint: `POST /chat`
- Accepts JSON payload:  
  ```json
  { "query": "user question here" }
