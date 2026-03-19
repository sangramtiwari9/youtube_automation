# 🎥 YouTube Bhakti Automation System

A Python-based automation system to generate **faceless YouTube Shorts videos** for Bhakti / Spiritual content.

This project automates:
- Script generation (AI)
- Voice generation (Text-to-Speech)
- Video creation (Image + Audio)
- Ready-to-upload video output

---

## 🚀 Features

- 🔁 End-to-end automation pipeline
- 🧠 AI-generated Hindi spiritual scripts
- 🔊 Natural AI voice generation
- 🎬 Auto video creation using FFmpeg
- 📦 Scalable architecture (can extend to 100+ videos/day)

---

## 📁 Project Structure
youtube-automation/
│── topics.json # Input topics
│── main.py # Main runner
│── script.py # Script generation
│── voice.py # Text-to-speech
│── video.py # Video creation
│── assets/ # Images (Bhakti related)
│── output/ # Generated audio & videos


---

## ⚙️ Requirements

- Python 3.8+
- FFmpeg
- OpenAI API Key
- ElevenLabs API Key

---

## 🛠️ Installation

### 

1. Clone or Create Project

```bash
mkdir youtube-automation
cd youtube-automation

2. Create Virtual Environment
python3 -m venv venv
source venv/bin/activate

3. Install Dependencies
pip install openai requests

4. Install FFmpeg

Mac (Homebrew):

brew install ffmpeg

Check installation:

ffmpeg -version

🔑 Setup API Keys
OpenAI

######
In script.py:

openai.api_key = "YOUR_OPENAI_KEY"

#########
ElevenLabs

In voice.py:

API_KEY = "YOUR_11LABS_KEY"

Also replace:

YOUR_VOICE_ID

##########
📌 Usage
1. Add Topics

Edit topics.json:

[
  "Hanuman mantra for protection",
  "Shiv mantra for success"
]
2. Add Image

Put at least one image inside:

assets/bg.jpg
3. Run Project
python main.py
📤 Output

Generated files will be saved in:

output/
├── audio_0.mp3
├── video_0.mp4
├── video_1.mp4

📈 Recommended Workflow

Generate 5–10 videos daily

Upload as YouTube Shorts

Use emotional titles

Stay consistent for 30 days

🔥 Future Improvements

✅ Auto subtitles (Whisper)

✅ Multiple images (slideshow)

✅ Background music

✅ YouTube auto upload (API)

✅ Scheduler (cron job)

✅ Database integration

⚠️ Notes

Do not copy copyrighted content

Use original scripts for monetization

Keep videos under 30 seconds for Shorts

💡 Scaling Idea

You can extend this system into:

Batch processing pipeline

Microservices architecture

Queue-based processing (Kafka/RabbitMQ)

SaaS for automated content creation

👨‍💻 Author

Built for scalable faceless YouTube automation 🚀



##########
git cmds

 ## Set globally (applies to all repositories)
git config --global user.name "sangramtiwari9"
git config --global user.email "sangram.tiwari9@gmail.com"

# Set for current repository only (run inside your repo)
git config user.name "sangramtiwari9"
git config user.email "sangram.tiwari9@gmail.com"

# 1. Create a .gitignore file in your project root
touch .gitignore

# 1. Initialize git in your project folder
git init

# 2. Stage all files for commit
git add .

# 3. Commit the files
git commit -m "Initial commit"




