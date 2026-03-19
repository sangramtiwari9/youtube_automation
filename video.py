import os

def create_video(image, audio, output):
    cmd = f"""
    ffmpeg -loop 1 -i {image} -i {audio} \
    -c:v libx264 -t 30 -pix_fmt yuv420p \
    -vf "scale=720:1280" {output}
    """
    os.system(cmd)