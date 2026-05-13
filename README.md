# HandTalk Backend

Backend FastAPI pour la reconnaissance de la langue des signes arabe.

## Stack

- Python
- FastAPI
- MediaPipe
- OpenCV

## Installation

```powershell
python -m venv venv
venv\Scripts\activate
pip install fastapi uvicorn mediapipe opencv-python websockets python-multipart
pip freeze > requirements.txt
uvicorn app.main:app --reload
```

## Test webcam

Dans un second terminal (avec le venv actif) :

```powershell
python test_webcam.py
```

