# SignTalk ISL: Audio & Text to Indian Sign Language Converter

SignTalk ISL is a sophisticated web-based application designed to bridge the communication gap for the speech and hearing impaired. The system captures live audio or manual text input, processes the natural language, and translates it into real-time Indian Sign Language (ISL) animations.

## 🚀 Key Features
* **Real-time Speech Recognition:** Leverages the Web Speech API for high-accuracy voice-to-text conversion.
* **Natural Language Processing:** Utilizes NLTK for text preprocessing, lemmatization, and tokenization to ensure grammatically correct sign sequencing.
* **3D Sign Animations:** Features a custom-built 3D character that performs precise ISL gestures.
* **Hybrid Input:** Supports both live microphone input and manual text entry for versatility.

## 🛠️ Technical Stack
* **Backend:** Django (Python)
* **Frontend:** HTML5, CSS3, JavaScript
* **NLP:** Natural Language Toolkit (NLTK)
* **Speech API:** JavaScript Web Speech API
* **Graphics:** 3D Animations via Blender

## 📋 Prerequisites
Before running the project, ensure you have the following:
* Python 3.7 or higher
* A modern web browser (Chrome or Edge recommended for Web Speech API support)
* Required Python libraries (see `requirements.txt`)

## ⚙️ Installation & Setup

1. **Clone the Repository**
   ```bash
   git clone https://github.com/Athiya-Farhanaz/SignTalk-ISL.git
   cd SignTalk-ISL
   ```
2. **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3. **Database Setup**
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```
4. **Run the Server**
    ```bash
    python manage.py runserver
    ```
5. **Access the App**
    Open your browser and navigate to [http://127.0.0.1:8000/](http://127.0.0.1:8000/).

# 🖥️ How to Use
- **Sign Up/Login:** Create an account to access the converter dashboard.
- **Speech Input:** Click the microphone icon and speak clearly. The system will transcribe your voice into text.
- **Text Input:** Alternatively, type your sentence directly into the input field.
- **Translate:** The system processes the text and triggers the 3D character to perform the corresponding signs.
---
*This project is licensed under the MIT License - see the LICENSE.md file for details.*