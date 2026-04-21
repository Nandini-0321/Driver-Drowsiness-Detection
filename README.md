# 🚗 Driver Drowsiness Detection  
### _Real-Time AI-Based Alert System for Safer Driving_

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=22&pause=1000&color=00C2FF&center=true&vCenter=true&width=650&lines=Real-Time+Drowsiness+Detection;AI+Powered+Driver+Safety+System;Preventing+Accidents+with+Computer+Vision" />
</p>

<p align="center">
  <img src="https://img.shields.io/github/stars/Nandini-0321/Driver-Drowsiness-Detection?style=for-the-badge" />
  <img src="https://img.shields.io/github/forks/Nandini-0321/Driver-Drowsiness-Detection?style=for-the-badge" />
  <img src="https://img.shields.io/github/license/Nandini-0321/Driver-Drowsiness-Detection?style=for-the-badge" />
</p>

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,flask,opencv,html,css,git,github,vscode" />
</p>

---

## 📌 Overview

This project is a real-time drowsiness detection system that monitors a person’s alertness using a webcam.  

It analyzes facial features—specifically eye closure and yawning—to identify early signs of fatigue and immediately triggers an alert. In real-world scenarios like driving or industrial work environments, even a moment of inattention can lead to serious consequences.

Instead of relying on manual observation, this system continuously processes live video input and provides instant feedback, acting as a preventive safety layer that helps reduce accident risks.

---

## ✨ Features

- 🎥 **Real-Time Monitoring** — Continuous webcam-based video analysis  
- 👁 **Eye Closure Detection** — Uses Eye Aspect Ratio (EAR) to track blinking patterns  
- 😮 **Yawning Detection** — Detects fatigue using Mouth Aspect Ratio (MAR)  
- 🚨 **Instant Alert System** — Triggers alarm when drowsiness is detected  
- 🧠 **Smart Threshold Logic** — Reduces false positives with time-based validation  
- 🌙 **Low-Light Handling** — Preprocessing enhances visibility in poor lighting  
- 📊 **Live Visual Feedback** — Displays EAR values, alerts, and status in real-time  

---

## 🛠 Tech Stack

**Languages**
- Python  

**Frameworks & Libraries**
- Flask  
- OpenCV  
- dlib  
- NumPy  
- imutils  

**Audio System**
- Pygame  

**Frontend**
- HTML, CSS (Bootstrap)  

**Tools**
- Git & GitHub  
- VS Code  

---

## 📂 Project Structure

```text
Driver-Drowsiness-Detection/
│── app.py                  # Flask app + video streaming
│── detector.py             # Core detection logic
│── alarm.py                # Alarm trigger system
│── utils/
│   └── ear.py              # EAR & MAR calculations
│── setup_project.py        # Setup script (models + audio)
│── static/                 # Alarm sound & assets
│── templates/              # Frontend UI
│── README.md               # Documentation
```

---

## ⚙️ How It Works

1. **Video Capture**  
   The webcam streams real-time video to the Flask server  

2. **Face Detection**  
   dlib identifies facial landmarks (eyes, mouth)  

3. **Feature Extraction**  
   - EAR → detects eye closure duration  
   - MAR → detects yawning patterns  

4. **Drowsiness Detection Logic**  
   - Prolonged eye closure OR frequent yawning triggers detection  

5. **Alert System**  
   - Alarm is activated using Pygame  
   - Visual warning appears on screen  

6. **Live Feedback**  
   - Displays EAR values, status, and alerts in real-time  

---

## ▶️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/Nandini-0321/Driver-Drowsiness-Detection.git
cd Driver-Drowsiness-Detection
```

### 2️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Setup Project
```bash
python setup_project.py
```

### 4️⃣ Run Application
```bash
python app.py
```

### 🌐 Open in Browser
http://127.0.0.1:5000

---

## 📸 Screenshots / Demo

You can enhance this section by adding:
- Real-time detection interface
- EAR/MAR overlay visualization
- Alert trigger moment
- Low-light detection example

---

## 🎬 Project Demo GIF Ideas
- 🎥 Webcam → detection → alarm trigger sequence
- 👁 Eye closing with EAR overlay visualization
- 😮 Yawning detection in real-time
- ⚡ Normal vs drowsy state comparison
- 🌙 Low-light detection performance

---

## 🚀 Future Improvements
- 📱 Mobile application integration (Android/iOS)
- 🚗 Integration with smart vehicle systems
- 🧠 Deep learning-based models (CNN/LSTM)
- 🌐 Cloud-based monitoring dashboard
- 📊 Drowsiness analytics & reporting
- 🎯 Personalized user calibration system

---

## 👨‍💻 Author

Hi, I’m **Nandini R**, an aspiring software engineer who enjoys building systems that solve real-world problems.

I’m particularly interested in combining AI with practical applications—whether it’s improving safety systems, designing intelligent chatbots, or developing platforms that create real impact. My work often explores areas like agriculture, finance, and automation, where technology can genuinely make a difference.

Through projects like this, I focus on building solutions that are not just technically sound but also meaningful and usable in real-life scenarios.

### 🔧 Skills
- Python, Java, C, C++
- HTML, CSS, JavaScript, PHP, Django
- MySQL
- Machine Learning, AI, Data Analysis
- Git, GitHub, VS Code

### 💼 Experience
- **AI with Python Internship** (Coincent)
- **Machine Learning Internship** (Yhills)
- **Full Stack Development Internship** (1Stop)
- **AWS Internship** (iStudio – ongoing)

---

## 📬 Contact
- 📧 **Email:** [nandini.33218@gmail.com](mailto:nandini.33218@gmail.com)
- 📞 **Phone:** +91 7204385773
- 💻 **GitHub:** [Nandini-0321](https://github.com/Nandini-0321)
- 🔗 **LinkedIn:** [Nandini R](http://www.linkedin.com/in/nandini3)

👉 **Feel free to connect for collaborations or opportunities.**

---

### 📊 GitHub Stats
<p align="center"> 
  <img src="https://github-readme-stats.vercel.app/api?username=Nandini-0321&show_icons=true&theme=tokyonight" /> 
  <img src="https://github-readme-streak-stats.herokuapp.com/?user=Nandini-0321&theme=tokyonight" /> 
</p>
