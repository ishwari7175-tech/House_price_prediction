# House Price Prediction

## Overview

House Price Prediction is a Machine Learning web application developed using Python and Streamlit. The application predicts the estimated price of a house based on important property features such as total area, number of bedrooms (BHK), bathrooms, and balconies.

The project uses the Bengaluru House Price dataset and a Linear Regression model to provide real-time house price predictions through an interactive dashboard.


## Features

- Real-time house price prediction
- Interactive user interface using Streamlit
- Model performance evaluation
- Data visualization and insights
- Responsive dashboard
- Simple and user-friendly design

## Project Structure


house_price_prediction/
│
├── assets/
│   └── house.jpg
│
├── components/
│   ├── hero.py
│   ├── metrics.py
│   ├── cards.py
│   └── style.py
│
├── dataset/
│   └── Bengaluru_House_Data.csv
│
├── models/
│   └── house_price_model.pkl
│
├── pages/
│   ├── 1_Home.py
│   ├── 2_Predict_Price.py
│   ├── 3_Model_Performance.py
│   ├── 4_Data_Insights.py
│   └── 5_About_Project.py
│
├── app.py
├── train_model.py
├── requirements.txt
└── README.md
```



## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Plotly
- Joblib



## Machine Learning Workflow

1. Data Collection
2. Data Preprocessing
3. Feature Selection
4. Train-Test Split
5. Model Training
6. Model Evaluation
7. House Price Prediction



## Dataset

**Dataset:** Bengaluru House Price Dataset

The dataset contains information about residential properties including:

- Total Area (Square Feet)
- Number of Bathrooms
- Number of Balconies
- Number of Bedrooms (BHK)
- House Price



## Model Used

Algorithm:

- Linear Regression

Evaluation Metrics:

- R² Score
- Root Mean Squared Error (RMSE)



## Installation

Clone the repository

```bash
git clone https://github.com/your-username/house_price_prediction.git
```

Move into the project directory

```bash
cd house_price_prediction
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## Application Pages

### Home
Provides an overview of the project, technologies used, workflow, and project features.

### Predict Price
Allows users to enter property details and predict the estimated house price.

### Model Performance
Displays the Linear Regression model evaluation using R² Score and RMSE along with performance charts.

### Data Insights
Shows interactive visualizations including:

- Missing Values
- Price Distribution
- Bathroom Distribution
- Balcony Distribution
- Top Locations
- Dataset Preview

### About Project
Contains project objectives, technologies used, workflow, and implementation details.

---

## Future Enhancements

- Support for multiple machine learning algorithms
- Location-based prediction
- Improved feature engineering
- Model comparison dashboard
- Cloud deployment
- User authentication
- Prediction history

---

## Screenshots

Add screenshots of the following pages:

- Home
- Predict Price
- Model Performance
- Data Insights
- About Project

---

## Author

Ishwari Rupawate

Artificial Intelligence and Data Science Student

---

## License

This project is developed for educational and internship purposes.