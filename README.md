# AIoT-Smart-Fruits-Guard
AIoT-based fruit storage monitoring and spoilage prediction system.


## 1. Project Overview

AIoT Smart Fruits Guard is an intelligent fruit storage monitoring system designed to monitor environmental conditions and predict fruit spoilage using Artificial Intelligence and Internet of Things (AIoT) technologies.

The system collects environmental data, including temperature, humidity, light intensity, and CO₂ levels. Sensor readings are transmitted to ThingSpeak for cloud-based monitoring and displayed through an interactive Streamlit dashboard.

A Machine Learning model based on Logistic Regression analyzes the collected data and predicts the fruit condition as **Good** or **Bad**.

## 2. Main Features

- Real-time environmental monitoring.
- Temperature, humidity, light, and CO₂ measurements.
- Cloud data transmission using ThingSpeak.
- AI-based fruit condition prediction.
- Interactive Streamlit dashboard.
- Visualization of sensor readings and system status.

## 3. Technologies Used

- Python
- Streamlit
- Scikit-learn
- Pandas
- ESP32
- Wokwi Simulator
- ThingSpeak
- Logistic Regression

## 4. Project Structure

```text
AIoT-Smart-Fruits-Guard/
│
├── app.py
├── requirements.txt
├── fruit_storage_logistic_regression.joblib
├── training_notebook.ipynb
└── README.md
```

## 5. Installation

Clone the repository:

```bash
git clone https://github.com/Mis-sou/AIoT-Smart-Fruits-Guard.git
```

Navigate to the project folder:

```bash
cd AIoT-Smart-Fruits-Guard
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## 6. Run the Application

Start the Streamlit dashboard:

```bash
streamlit run app.py
```
### Wokwi Simulation

[Click here to view the Wokwi simulation](https://wokwi.com/projects/480407267300602881)
## 7. Project Demonstration

The system includes a Wokwi simulation, ThingSpeak cloud monitoring, and an interactive dashboard for visualizing sensor readings and AI predictions.

