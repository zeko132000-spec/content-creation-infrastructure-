# تعليق صوتي عربي من ملف نصي باستخدام edge-tts
# الاستخدام: python tts_narration.py script.txt narration.mp3
import sys, asyncio, edge_tts

async def main():
    text = open(sys.argv[1], encoding="utf-8").read()
    await edge_tts.Communicate(text, voice="ar-EG-SalmaNeural").save(sys.argv[2])
    print("تم:", sys.argv[2])

asyncio.run(main())
