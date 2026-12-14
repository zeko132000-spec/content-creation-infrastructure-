# تفريغ صوت إلى ترجمة SRT باستخدام faster-whisper
# الاستخدام: python transcribe_to_srt.py input.mp3 output.srt
import sys
from faster_whisper import WhisperModel

def fmt(s):
    h, r = divmod(int(s), 3600); m, sec = divmod(r, 60)
    return f"{h:02d}:{m:02d}:{sec:02d},{int((s-int(s))*1000):03d}"

model = WhisperModel("medium", device="auto", compute_type="auto")
segments, info = model.transcribe(sys.argv[1], language="ar", vad_filter=True)
with open(sys.argv[2], "w", encoding="utf-8") as f:
    for i, seg in enumerate(segments, 1):
        f.write(f"{i}\n{fmt(seg.start)} --> {fmt(seg.end)}\n{seg.text.strip()}\n\n")
print("تم:", sys.argv[2])
