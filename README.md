# 🔊 Text-to-Speech (TTS) Application

A simple and efficient **Text-to-Speech (TTS)** application built using Python. This project converts written text into spoken audio using NLP libraries and speech synthesis tools.

---

##  Features

*  Convert text into speech
*  Fast and lightweight implementation
*  Basic NLP processing using NLTK & spaCy
*  Audio output using pyttsx3 (offline support)
*  Easy to run and extend

---

##  Project Structure

```id="j2v7k8"
Text-to-Speech/
│── nlp_env/            # Virtual environment (should be ignored)
│── main.py             # Main application script
│── requirements.txt    # Project dependencies
│── .gitignore          # Ignored files
```

---

##  Important Note

 The `nlp_env/` folder should NOT be pushed to GitHub.
It contains your local virtual environment.

 Add this to your `.gitignore`:

```bash id="w9k2lm"
nlp_env/
venv/
__pycache__/
```

---

##  Installation

1. Clone the repository:

```bash id="h3n2qp"
git clone https://github.com/Kpellehboy/Text-to-Speech.git
cd Text-to-Speech
```

2. Create a virtual environment:

```bash id="p0k9zs"
python -m venv venv
```

3. Activate the environment:

* Windows:

```bash id="z1x8cv"
venv\Scripts\activate
```

* Mac/Linux:

```bash id="b7n4qm"
source venv/bin/activate
```

4. Install dependencies:

```bash id="k8s3lp"
pip install -r requirements.txt
```

---

##  Requirements

```id="c6v9qd"
pyttsx3==2.90
nltk==3.8.1
spacy==3.7.2
```

---

##  Usage

Run the main script:

```bash id="v4d2pa"
python main.py
```

Example:

```python id="s7k1le"
import pyttsx3

engine = pyttsx3.init()
engine.say("Hello, welcome to Text to Speech project!")
engine.runAndWait()
```

---

##  How It Works

* **pyttsx3** → Converts text to speech (offline)
* **NLTK** → Text preprocessing (tokenization, etc.)
* **spaCy** → Advanced NLP processing

---

##  Future Improvements

*  Add voice selection (male/female)
*  Multi-language support
*  Save speech as audio file
*  Improve NLP preprocessing
*  Build a web interface (Flask / FastAPI)

---

##  Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Push and open a Pull Request

---

## 👤 Author

**Elijah M. Flomo**
GitHub: https://github.com/Kpellehboy

---

⭐ If you like this project, give it a star!
