\# Iris ML API - MLOps Project



Live API: https://mlops-marks-api-1.onrender.com



A complete MLOps pipeline: Train -> Serve -> Dockerize -> CI/CD -> Deploy



\## Features

\- Scikit-learn Iris classifier (setosa / versicolor / virginica)

\- Flask REST API

\- Docker containerized

\- GitHub Actions CI (auto-test on every push)

\- Deployed on Render



\## API Usage



GET / returns {"message": "Iris ML API is running!"}



POST /predict with {"features":\[5.1, 3.5, 1.4, 0.2]} returns {"prediction": "setosa"}



\## Run Locally

pip install -r requirements.txt

python train.py

python app.py



\## Run with Docker

docker build -t iris-ml:v1 .

docker run -p 5000:5000 iris-ml:v1



\## Tech Stack

Python, Flask, scikit-learn, Docker, GitHub Actions, Render

