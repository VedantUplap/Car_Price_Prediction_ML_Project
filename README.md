#  Car Price Prediction

A Machine Learning web application that predicts the selling price of used cars based on various features such as car model, company, manufacturing year, fuel type, and kilometers driven.

##  Project Overview

This project uses a Linear Regression model trained on a dataset of used cars. The trained model is deployed using Streamlit, allowing users to interact with the model through a simple and user-friendly web interface.

##  Features

* Predict used car prices instantly
* Interactive Streamlit user interface
* Dynamic car model selection based on company
* Supports multiple fuel types
* Real-time price estimation
* Machine Learning model built using Scikit-Learn

##  Technologies Used

* Python
* Pandas
* NumPy
* Scikit-Learn
* Streamlit
* Pickle

##  Project Structure

```text
Car_Price_Prediction_ML/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── Model/
│   └── LinearRegressionModel.pkl
│
├── cleaned_dataset/
│   └── cleaned_car_data.csv
│
└── Notebook/
    └── Car_Price_Prediction.ipynb
```

##  Dataset

The dataset contains information about used cars, including:

* Car Name
* Company
* Manufacturing Year
* Kilometers Driven
* Fuel Type
* Selling Price

### Data Cleaning Performed

* Removed rows with invalid years
* Removed records with missing fuel type
* Converted price values to numeric format
* Converted kilometers driven to integer values
* Removed entries containing "Ask For Price"
* Reset dataset indices after cleaning

##  Machine Learning Workflow

### Data Preprocessing

* Cleaned and transformed raw data
* Handled categorical features using One-Hot Encoding
* Prepared feature matrix and target variable

### Model Building

* Train-Test Split
* OneHotEncoder
* ColumnTransformer
* Linear Regression
* Scikit-Learn Pipeline

### Model Evaluation

The model achieved an **R² Score of approximately 0.89**, indicating strong predictive performance on the dataset.

##  Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd Car_Price_Prediction_ML
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment:

### macOS/Linux

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will open in your browser automatically.

##  Application Preview

The web application allows users to:

1. Select a car company
2. Select a car model
3. Choose manufacturing year
4. Select fuel type
5. Enter kilometers driven
6. Predict the estimated selling price


## 👨‍💻 Author

Vedant Uplap

B.Tech Computer Science Engineering (CSE)


