\# PhishEye — AI-Based Phishing Detection System



An AI-powered phishing URL detection system built with Python, XGBoost and Flask.



\## Features

\- Real-time URL phishing detection using Machine Learning

\- XGBoost model trained on 50,000+ URLs with 95% accuracy

\- Beautiful cybersecurity themed web interface

\- Batch URL scanning

\- Scan history and statistics dashboard

\- Feature analysis breakdown



\## Tech Stack

\- Python 3.13

\- XGBoost + Scikit-learn

\- Flask REST API

\- HTML/CSS/JavaScript



\## Setup Instructions



\### 1. Clone the repository

git clone https://github.com/Meghana-306/Phisheye--AI-Based-Phishing-Detection-.git

cd Phisheye--AI-Based-Phishing-Detection-



\### 2. Create virtual environment

python -m venv venv

venv\\Scripts\\activate



\### 3. Install dependencies

pip install -r requirements.txt



\### 4. Download dataset

Download malicious\_phish.csv from Kaggle and place in data/ folder

https://www.kaggle.com/datasets/sid321axn/malicious-urls-dataset



\### 5. Train the model

python models/prepare\_data.py

python models/train\_model.py



\### 6. Run the application

python api/app.py



\### 7. Open browser

Go to http://localhost:5000



\## Project Structure

phishing\_detector/

├── api/

│   ├── app.py

│   └── index.html

├── data/

├── features/

│   └── url\_features.py

├── models/

│   ├── prepare\_data.py

│   └── train\_model.py

├── predict.py

└── requirements.txt

