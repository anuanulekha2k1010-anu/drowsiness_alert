from gtts import gTTS

text = "Wake up! Drowsiness detected! Please stay alert!"

tts = gTTS(text=text, lang='en')

tts.save("alarm.mp3")

print("alarm.mp3 created successfully!")
