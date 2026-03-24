# 🤖 GenAI API Integration Assignment

## 👤 Name: Prajwal B G

---

## 📌 Assignment Overview

This assignment demonstrates the integration of multiple Generative AI APIs using Python.
Each API is implemented in a separate Python file with proper structure and error handling.

Additionally, a **multi-API system** is developed that allows users to select different AI providers and get responses dynamically from a single interface.

---

## 🚀 APIs Implemented

* ✅ Groq API
* ✅ Google Gemini API
* ✅ Cohere API
* ✅ Hugging Face API
* ✅ Ollama (Local Model)

---

## 📂 Project Structure

```
ai-api-integration/
│
├── groq_example.py
├── gemini_example.py
├── cohere_example.py
├── huggingface_example.py
├── ollama_example.py
├── multi_api_query.py
│
├── .env
├── .gitignore
├── requirements.txt
├── README.md
│
└── screenshots/
```

---

## ⚙️ Setup Instructions

### 1️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 2️⃣ Add API Keys

Create a `.env` file in the project directory and add:

```
GROQ_API_KEY=your_key_here
GOOGLE_API_KEY=your_key_here
COHERE_API_KEY=your_key_here
HUGGINGFACE_API_KEY=your_key_here
```

⚠️ **Important:**

* Do not share or upload your `.env` file
* Add `.env` to `.gitignore`

---

### 3️⃣ Run Individual Programs

Example:

```bash
python groq_example.py
```

Similarly, you can run:

* `gemini_example.py`
* `cohere_example.py`
* `huggingface_example.py`
* `ollama_example.py`

---

### 4️⃣ Run Multi API Program (Bonus Feature)

```bash
python multi_api_query.py
```

### Features:

* Select AI provider from menu
* Enter prompt
* Get response from selected API

---

## 🧠 Key Concepts Learned

* Integration of multiple AI APIs
* Handling API keys securely using `.env`
* Error handling and debugging real-world APIs
* Differences between cloud APIs and local models
* Model compatibility issues
* Building scalable and modular Python applications

---

## ⚠️ Challenges Faced

* Frequent model deprecation (Groq & Cohere)
* Hugging Face API routing and access limitations
* Gemini network/DNS issues during execution
* Handling different API formats and responses
* Managing local model setup in Ollama

---

## 🏁 Conclusion

This assignment provided practical experience in integrating multiple Generative AI APIs into a single system.
It improved understanding of API workflows, error handling, and real-world debugging.

The multi-API system demonstrates how different AI providers can be used efficiently within one application.

---

## 📸 Screenshots

### 🔹 Groq Output

![Groq](screenshots/groq_output.png)

### 🔹 Gemini Output

![Gemini](screenshots/gemini_output1.png)
![Gemini](screenshots/gemini_output2.png)

### 🔹 Cohere Output

![Cohere](screenshots/cohere_output.png)

### 🔹 Hugging Face Output

![HuggingFace](screenshots/huggingface_output.png)

### 🔹 Ollama Output

![Ollama](screenshots/ollama_output.png)

### 🔹 Multi API Output

![Multi API](screenshots/multi_api_output.png)

---
