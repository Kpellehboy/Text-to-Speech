import pyttsx3

engine = pyttsx3.init()

# Setup
engine.setProperty('rate', 160)
engine.setProperty('volume', 0.9)

text = "Artificial Intelligence is transforming education. Text to Speech technology helps visually impaired students learn effectively by listening to the study material."

print("Speaking now...")
engine.say(text)
engine.runAndWait() # This line is critical!