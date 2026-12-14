# تجميع فيديو من صور + تعليق صوتي + ترجمة باستخدام FFmpeg
# الاستخدام: python assemble_video.py narration.mp3 subs.srt img1.jpg img2.jpg ... output.mp4
import sys, subprocess, pathlib

audio, subs, *imgs, out = sys.argv[1:]
lst = pathlib.Path("slides.txt")
lst.write_text("".join(f"file '{i}'\nduration 5\n" for i in imgs) + f"file '{imgs[-1]}'\n")
subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i","slides.txt","-i",audio,
                "-vf",f"scale=1920:1080,subtitles={subs}","-c:v","libx264","-c:a","aac",
                "-shortest",out], check=True)
print("تم:", out)
