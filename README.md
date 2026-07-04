# 📰 Fake News Detection

An AI-powered web application that classifies news articles as **Real** or **Fake** using the **BERT Transformer Model**. The application is built with **Python, Flask, PyTorch, Hugging Face Transformers, and SQLite**, providing a simple and user-friendly interface for fake news detection.

---

## 🚀 Features

- 🤖 Fake news detection using the **BERT Transformer Model**
- 🌐 Interactive web application built with **Flask**
- 🎨 Modern dark-themed responsive user interface
- 📊 Displays prediction confidence score
- 💾 Automatically saves predictions in an **SQLite** database
- 📜 Prediction history page
- ⚡ Fast and accurate inference
- 📱 Responsive design using **Bootstrap 5**

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Programming Language | Python |
| Framework | Flask |
| Deep Learning | PyTorch |
| NLP Model | BERT (Hugging Face Transformers) |
| Database | SQLite |
| Frontend | HTML, CSS, Bootstrap 5, JavaScript |

---

## 📂 Project Structure

```text
Fake-News-Detection/
│
├── app.py
├── database/
│   └── predictions.db
│
├── dataset/
├── models/
├── notebooks/
├── screenshots/
│   ├── home.png
│   ├── result.png
│   └── history.png
│
├── src/
│   ├── database.py
│   └── predict.py
│
├── static/
│   ├── css/
│   └── js/
│
├── templates/
│   ├── index.html
│   └── history.html
│
├── requirements.txt
└── README.md
```

---

# 📸 Screenshots

## 🏠 Home Page

![Home Page](screenshots/home.png)

---

## 🔍 Prediction Result

![Prediction Result](screenshots/result.png)

---

## 📜 Prediction History

![Prediction History](screenshots/history.png)

---

# ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Fake-News-Detection.git
```

### 2️⃣ Navigate to the project

```bash
cd Fake-News-Detection
```

### 3️⃣ Create a virtual environment

**Windows**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 5️⃣ Run the application

```bash
python app.py
```

### 6️⃣ Open in your browser

```
http://127.0.0.1:5000
```

---

# 📖 How It Works

1. The user pastes a news article into the text box.
2. The text is tokenized using the **BERT tokenizer**.
3. The trained **BERT model** predicts whether the news is **Real** or **Fake**.
4. The prediction and confidence score are displayed.
5. The result is automatically stored in the SQLite database.
6. Users can view previous predictions on the **Prediction History** page.

---

# 📊 Project Highlights

- ✔️ Transformer-based NLP model
- ✔️ Deep learning text classification
- ✔️ Database integration with SQLite
- ✔️ Modern responsive web interface
- ✔️ Prediction history management
- ✔️ Clean and modular project structure

---

# 🔮 Future Improvements

- User authentication
- Export prediction history to CSV
- Search and filter prediction history
- REST API support
- Cloud deployment (Render / Railway)
- Multi-language fake news detection

---

# 👨‍💻 Developer

**Aayush**

B.Tech Computer Science Engineering (AI & ML)

IMS Engineering College

---

## 📜 License

This project is licensed under the **MIT License**.

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!

---

## 📦 Trained Model

The trained BERT model is not included in this repository because it exceeds GitHub's file size limit.

### Download the trained model

📥 Google Drive:
https://drive.google.com/file/d/1dsdED9v3vOzVnRYOvNDT_JdLSLU0oB5u/view?usp=sharing

After downloading, extract the ZIP file and place the `bert_fake_news_model` folder inside:

```text
models/
```

Then run:

```bash
python app.py
```