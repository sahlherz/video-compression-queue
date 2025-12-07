import subprocess

#Running the ffmpeg command
def compress_video(input_path, output_path, codec="libx265", preset="slow", crf="30"):
    cmd = [
        "ffmpeg",
        "-i", input_path,
        "-c:v", codec,
        "-preset", preset,
        "-crf", crf,
        "-c:a", "copy",
        output_path
    ]
    subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    

