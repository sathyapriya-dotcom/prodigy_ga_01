# 🌟 Mood-Based Motivational Text Generator

A simple and interactive web application that generates **motivational quotes based on the user's mood**.  
Users can choose a mood (😊 Happy, 😢 Sad, 😐 Neutral, 😫 Stressed), and the app displays a **random uplifting quote** from a custom dataset.

---

## ✨ Features
- 🎭 Mood selection using expressive emojis  
- 💬 Random motivational quote generator  
- 🌈 Smooth & aesthetic **bubble animation background**  
- ⚡ Fast Flask backend API  
- 📱 Clean and responsive UI  
- 🗂️ Easily editable dataset (`mood_data.txt`)

---

## 📁 Project Structure
```
Mood-Motivational-App/
│
├── backend/
│   ├── app.py
│   └── mood_data.txt
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
└── venv/ (optional)
```

---

## 🛠️ Tech Stack
- 🐍 Python (Flask)
- 🌐 HTML  
- 🎨 CSS  
- 🧠 JavaScript  

---

## 🚀 Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/sathyapriya-dotcom/mood-motivational-app.git
cd mood-motivational-app
```

### 2️⃣ Create Virtual Environment
```bash
python -m venv venv
```

### 3️⃣ Activate Environment  
**Windows:**
```bash
venv\Scripts\activate
```

### 4️⃣ Install Required Packages
```bash
pip install flask
```

### 5️⃣ Run the Backend Server
```bash
cd backend
python app.py
```

Backend will start at:
```
http://127.0.0.1:5000/generate
```

### 6️⃣ Open the Frontend  
Open:
```
frontend/index.html
```
in your browser.

---

## 📘 Dataset Format (`mood_data.txt`)
```
[Mood: Happy]
You're glowing today! Keep shining!
Happiness looks beautiful on you.
Small joys create big memories — enjoy every moment.
Your smile is your superpower.
You are a little sunshine for the world.

[Mood: Sad]
It's okay to feel low — this moment will pass.
Even the darkest nights end with sunrise.
You are stronger than you think.
Breathe. Healing takes time.
You are not alone — you matter.
```

---

## ⚙️ How It Works
1. 🟡 User clicks a mood emoji  
2. 📩 JavaScript sends a POST request to Flask  
3. 🎯 Flask picks a random quote from the dataset  
4. 🌟 The quote appears on the UI  

---

## 📚 What I Learned
- Understanding **text generation concepts**  
- Building Flask APIs  
- Designing a custom dataset  
- Connecting frontend ↔ backend  
- Creating minimal UI animations  

---

## 🚧 Future Enhancements
- 🤖 Integrate GPT-2 / GPT-Neo for real AI text generation  
- 🎧 Add voice-based motivational output  
- 💾 Add user history or login  
- 🎨 Add theme customization  
- 📸 Add image-based quotes  

---

## 🤝 Contributing
Contributions are welcome!  
Feel free to open an issue or submit a pull request.

---

## 📬 Contact
**Your Name**  
📧 your-sathyapriya0523@gmail.com
🔗 LinkedIn:https://www.linkedin.com/in/sathya-priya-a70740286?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app

---

## ⭐ Support
If you like this project, please **star ⭐ the repository**!
