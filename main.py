import json
from script import generate_script
from voice import generate_voice
from video import create_video

with open("topics.json") as f:
    topics = json.load(f)

for i, topic in enumerate(topics):
    print(f"Processing: {topic}")

    script = generate_script(topic)

    audio_file = f"output/audio_{i}.mp3"
    video_file = f"output/video_{i}.mp4"
    image_file = "assets/bg.jpg"  # static bhakti image

    generate_voice(script, audio_file)
    create_video(image_file, audio_file, video_file)