# Insurance Premium Predictor
## Project Overview

Insurance Premium Predictor is a Machine Learning-based web application that predicts an individual's insurance premium category based on personal, financial, and lifestyle information.

The project uses a RandomForestClassifier trained on a CSV dataset containing features such as age, weight, height, annual income, smoking habits, city, and occupation to classify individuals into different insurance premium categories.

The dataset is cleaned and preprocessed using Pandas, while Scikit-learn is used to build a machine learning pipeline and train the classification model. The trained model is serialized and saved as model.pkl for reuse during prediction.

The application provides an interactive user interface built with Streamlit, allowing users to enter their details and obtain an insurance premium category prediction. A FastAPI backend handles the /predict API endpoint, validates user inputs and API responses, and returns the predicted insurance category along with the model's confidence score.

The application also includes a Dockerfile to containerize the project, simplifying deployment and ensuring a consistent execution environment.

## Tech Stack
Programming Language: Python 3.10
Data Processing: Pandas, NumPy
Machine Learning: Scikit-learn, RandomForestClassifier
Model Serialization: Pickle
Frontend: Streamlit
Backend / API: FastAPI
Containerization: Docker
Features
Predicts insurance premium categories using a trained Random Forest classification model.
Accepts user inputs such as age, weight, height, income, smoking status, city, and occupation.
Uses a Scikit-learn preprocessing and classification pipeline.
Provides predictions along with confidence scores.
Implements input validation and API response validation using FastAPI.
Provides an interactive interface through Streamlit.
Supports Docker-based application deployment.

## Running the Project Using Docker
### 1. Clone the Repository
- git clone https://github.com/nauman831/in5urance-premium-predictor.git 
- cd in5urance-premium-predictor

### 2. Build the Docker Image
- docker build -t insurance-premium-predictor .

### 3. Run the Docker Container
- docker run -d -p 8000:8000 -p 8501:8501 --name insurance-app insurance-premium-predictor

### 4. Access the Application

Once the container is running, access the application through:

- FastAPI Backend: http://localhost:8000
- FastAPI Swagger Documentation: http://localhost:8000/docs
- Streamlit Frontend: http://localhost:8501
### 5. Stop the Container
- docker stop insurance-app


### To remove the container:
- docker rm insurance-app


Note: The Dockerfile uses start.sh to launch the FastAPI and Streamlit applications. Ensure that this script starts both services and that the necessary dependencies are listed in requirements.txt.
