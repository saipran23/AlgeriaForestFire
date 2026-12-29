# FireWatch AI — Algerian Forest Fire Prediction

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Ridge%20Regression-blue?style=for-the-badge)


[![Live Demo](https://img.shields.io/badge/Live_Demo-Visit_Website-2ea44f?style=for-the-badge&logo=amazonaws)](http://algeriaforestfire-env.eba-2kc5qpm5.ap-south-1.elasticbeanstalk.com/)

## Overview

FireWatch AI is an end-to-end machine learning web application that predicts the **Fire Weather Index (FWI)** using weather conditions and forest fire-related parameters from the Algerian Forest Fires dataset.

The project integrates a trained Ridge Regression model with a Flask backend and a web interface, allowing users to enter environmental data and receive an estimated FWI value.

## Problem Statement

Forest fires can cause serious environmental and economic damage. Understanding weather conditions associated with fire danger can support awareness and preparedness. This project demonstrates how machine learning can estimate FWI from environmental observations.

## Features

- Fire Weather Index prediction using Ridge Regression.
- Interactive web interface for entering environmental parameters.
- Flask backend for handling prediction requests.
- Feature scaling using StandardScaler.
- Serialized model and scaler for inference without retraining.
- End-to-end integration of machine learning and web development.

## Tech Stack

| Category | Technologies |
| --- | --- |
| Programming | Python |
| Machine Learning | Scikit-learn, Ridge Regression |
| Data Processing | Pandas, NumPy |
| Backend | Flask |
| Frontend | HTML, CSS, Jinja2 |
| Model Serialization | Pickle |

## Dataset

The project uses the [Algerian Forest Fires dataset](https://archive.ics.uci.edu/dataset/547/algerian+forest+fires+dataset) from the UCI Machine Learning Repository. It contains 244 observations collected from the Bejaia and Sidi Bel-Abbes regions of Algeria during June–September 2012.

### Input Features

| Feature | Description |
| --- | --- |
| Temperature | Temperature in degrees Celsius |
| RH | Relative humidity (%) |
| Ws | Wind speed (km/h) |
| Rain | Rainfall (mm) |
| FFMC | Fine Fuel Moisture Code |
| DMC | Duff Moisture Code |
| ISI | Initial Spread Index |
| Classes | Encoded fire or not-fire class |
| Region | Encoded geographical region |

**Target variable:** Fire Weather Index (FWI).

## System Architecture

```mermaid
flowchart TD
    A[User Interface] --> B[Flask Backend]
    B --> C[Input Processing]
    C --> D[StandardScaler]
    D --> E[Ridge Regression Model]
    E --> F[FWI Prediction]
    F --> G[Display Result]
```

## Machine Learning Workflow

1. Load and clean the dataset.
2. Explore the data and identify relevant features.
3. Encode categorical variables.
4. Split the data into training and testing sets.
5. Fit StandardScaler on training data and transform features.
6. Train and evaluate the Ridge Regression model.
7. Save the trained model and scaler using Pickle.
8. Integrate the saved artifacts with Flask for prediction.

Ridge Regression uses L2 regularization to reduce the effect of large model coefficients and help control overfitting.

## Project Structure

Illustrative layout based on the application components; adjust the entry-point filename to match the repository.

```text
FireWatch-AI/
├── models/
│   ├── ridge.pkl
│   └── scaler.pkl
├── static/
│   └── style.css
├── templates/
│   └── home.html
├── application.py
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd <repository-folder>
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

If a requirements file is not available, install Flask, NumPy, Pandas and scikit-learn using versions compatible with the saved model.

### 4. Run the application

```bash
python application.py
```

Replace `application.py` with the actual Flask entry-point filename if different. Open http://127.0.0.1:5000 in your browser.

## Application Routes

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | Display the home page |
| POST | `/predict` | Process input and generate an FWI prediction |

## Future Improvements

- Add input validation and structured error handling.
- Display model evaluation metrics such as MAE, RMSE and R².
- Integrate real-time weather data through an API.
- Add automated backend tests and CI/CD.
- Deploy the application using AWS Elastic Beanstalk.
- Evaluate a model without the fire-class feature to avoid potential target leakage in prospective predictions.

## Limitations

This is an educational machine learning project, not an operational wildfire warning system. FWI estimates do not directly represent the probability of a forest fire. The model is based on a small historical dataset, and the fire-class input may not be available before a fire occurs. Some inputs are also components of the FWI calculation itself. Predictions should not be used for emergency or safety decisions.

## Author

**Alchuri Sai Praneeth Reddy**

Built as a practical project combining machine learning, backend development and web application integration.

---

If you find this project useful, consider giving the repository a star.
