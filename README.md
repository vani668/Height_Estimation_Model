# 📏 Height Estimation Model

A machine learning-based web application that predicts a person's height using **Age, Gender, and Weight** as input features. The project combines **Data Science, Machine Learning, Flask Web Development, and SQLite database integration** into an end-to-end prediction system.

---

## 📌 Project Overview

The **Height Estimation Model** is developed to estimate a person's height based on selected input characteristics such as age, gender, and weight.

The project follows an end-to-end **Data Science and Machine Learning lifecycle**, including data collection, data cleaning, preprocessing, exploratory data analysis, model training, evaluation, model saving, and integration with a Flask web application.

The trained machine learning model is integrated into a web interface where users can enter their details and obtain an estimated height. The application also maintains prediction-related information using a **SQLite database**.

---

## 🎯 Objectives

* Develop a machine learning model for height estimation.
* Perform data cleaning and preprocessing.
* Analyze relationships between input features and height.
* Perform Exploratory Data Analysis (EDA).
* Train a supervised machine learning model.
* Evaluate the model using regression metrics.
* Save the trained model for application use.
* Integrate the model with a Flask web application.
* Provide a simple and user-friendly prediction interface.
* Store application and prediction information using SQLite.
* Demonstrate a complete end-to-end Data Science project.

---

## 🔄 Data Science Lifecycle

```text
Data Collection
       ↓
Data Cleaning
       ↓
Data Preprocessing
       ↓
Exploratory Data Analysis
       ↓
Feature Selection
       ↓
Train-Test Split
       ↓
Model Training
       ↓
Model Evaluation
       ↓
Model Saving
       ↓
Flask Integration
       ↓
SQLite Database Integration
       ↓
Web Application
       ↓
Height Prediction
```

---

## 📊 Dataset

The project uses a dataset containing information related to age, gender, weight, and height.

### Features

| Feature | Description                               |
| ------- | ----------------------------------------- |
| Age     | Age of the individual                     |
| Gender  | Gender of the individual                  |
| Weight  | Weight of the individual                  |
| Height  | Actual height used as the target variable |

### Input Features

```text
Age
Gender
Weight
```

### Target Variable

```text
Height
```

---

## 🧹 Data Cleaning and Preprocessing

Data preprocessing was performed before training the machine learning model.

The process included:

* Understanding the dataset structure.
* Checking missing values.
* Handling invalid or incomplete records.
* Checking duplicate records.
* Examining data types.
* Converting categorical variables into suitable numerical representations.
* Selecting relevant features.
* Preparing input and target variables.
* Splitting the dataset into training and testing sets.

Data preprocessing helped prepare the dataset for effective machine learning model development.

---

## 📈 Exploratory Data Analysis

Exploratory Data Analysis was performed to understand the dataset and identify relationships between the features and height.

The project uses:

* **Pandas** for data analysis.
* **Matplotlib** for visualization.
* **Seaborn** for statistical visualization.

EDA includes analysis of:

* Age distribution.
* Weight distribution.
* Height distribution.
* Gender distribution.
* Relationship between weight and height.
* Relationship between age and height.
* Feature correlations.

Visual analysis helped understand patterns and relationships within the dataset before model development.

---

## 🤖 Machine Learning Model

### Linear Regression

The project uses **Linear Regression** to predict height.

Linear Regression is a supervised machine learning algorithm used to predict a continuous numerical value based on one or more independent variables.

### Model Configuration

```text
Input Features:
    Age
    Gender
    Weight

Target:
    Height

Algorithm:
    Linear Regression
```

The model learns the relationship between the input features and height from the training data and uses that relationship to generate predictions for new inputs.

---

## 🧪 Model Training

The processed dataset was divided into training and testing data.

```text
Dataset
   ↓
Data Preprocessing
   ↓
Train-Test Split
   ↓
Training Dataset
   ↓
Linear Regression Model
   ↓
Trained Model
```

The model was trained using **Scikit-learn**.

After training, the model can be saved and reused by the Flask application instead of training the model every time the application starts.

Example model serialization:

```python
import joblib

joblib.dump(model, "model.pkl")
```

The saved model can be loaded by the Flask application:

```python
model = joblib.load("model.pkl")
```

---

## 📊 Model Evaluation

The model performance was evaluated using regression evaluation metrics.

### Evaluation Metrics

| Metric                    | Score |
| ------------------------- | ----: |
| Mean Absolute Error (MAE) |  3.95 |
| Mean Squared Error (MSE)  | 35.79 |
| R² Score                  | 0.969 |

### Mean Absolute Error — MAE

MAE measures the average absolute difference between the actual values and predicted values.

A lower MAE indicates that predictions are closer to the actual values.

### Mean Squared Error — MSE

MSE measures the average squared difference between actual and predicted values.

A lower MSE indicates better prediction performance.

### R² Score

R² measures how well the model explains the variation in the target variable.

The obtained **R² score of 0.969** indicates a strong model fit on the evaluation data.

---

## 🌐 Flask Web Application

The trained machine learning model is integrated into a **Flask-based web application**.

The application provides a user interface where users can enter the required information and obtain a predicted height.

### Application Workflow

```text
User
 ↓
Open Web Application
 ↓
Enter Age
 ↓
Select Gender
 ↓
Enter Weight
 ↓
Submit
 ↓
Flask Backend
 ↓
Load Machine Learning Model
 ↓
Generate Prediction
 ↓
Display Estimated Height
 ↓
Store Prediction Information
```

---

## 🖥️ Web Application Features

### 📏 Height Prediction

Users can enter:

* Age
* Gender
* Weight

The application processes the information and returns an estimated height.

### 📊 Prediction Result

The predicted height is displayed through the web interface after the user submits the input.

### 📋 Prediction History

The application can maintain prediction-related information using the SQLite database.

### 🎨 User Interface

The frontend is developed using:

* HTML
* CSS
* Bootstrap

The interface is designed to provide a simple and accessible user experience.

---

## 🗄️ Database

The project uses **SQLite** for database management.

SQLite is a lightweight relational database that can be integrated directly into Python applications without requiring a separate database server.

The project uses Python's:

```python
import sqlite3
```

for database connectivity.

### Database Workflow

```text
Flask Application
       ↓
     SQLite
       ↓
Application / Prediction Data
```

---

## 🛠️ Technologies Used

### Programming

* Python

### Data Science

* Pandas
* NumPy
* Matplotlib
* Seaborn

### Machine Learning

* Scikit-learn
* Linear Regression
* Joblib

### Web Development

* Flask
* HTML
* CSS
* Bootstrap

### Database

* SQLite
* Python SQLite3

### Development Tools

* Visual Studio Code
* Jupyter Notebook
* Google Colab
* GitHub

---

## 📁 Project Structure

```text
height_estimation_model/
│
├── static/
│   ├── chart.png
│   └── style.css
│
├── templates/
│   ├── history.html
│   ├── index.html
│   └── result.html
│
├── app.py
├── height_data.csv
├── predictions.db
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/height-estimation-model.git
```

### 2. Navigate to the Project

```bash
cd height-estimation-model
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### macOS / Linux

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

After installing the required packages, run:

```bash
python app.py
```

The Flask application will start locally.

Open the URL displayed in the terminal, usually:

```text
http://127.0.0.1:5000/
```

---

## 🧪 Example Prediction

### Input

```text
Age     : 22
Gender  : Female
Weight  : 55 kg
```

### Output

```text
Estimated Height: Model Prediction
```

The actual prediction is generated dynamically by the trained machine learning model.

---

## 📸 Screenshots

Add screenshots of your actual application below.

### Home / Prediction Page

```text
Add your application screenshot here
```

### Prediction Result

```text
Add your prediction result screenshot here
```

### Prediction History

```text
Add your history page screenshot here
```

---

## ⭐ Key Features

* 📊 Data cleaning and preprocessing
* 📈 Exploratory Data Analysis
* 🤖 Linear Regression model
* 📏 Height prediction
* 🌐 Flask web application
* 🗄️ SQLite database integration
* 📋 Prediction history
* 💾 Machine learning model serialization
* 🎨 HTML/CSS/Bootstrap interface
* 🔄 End-to-end machine learning workflow

---

## 🎓 Skills Demonstrated

This project demonstrates practical knowledge of:

* Python Programming
* Data Cleaning
* Data Preprocessing
* Exploratory Data Analysis
* Data Visualization
* Feature Selection
* Supervised Machine Learning
* Linear Regression
* Model Evaluation
* Model Serialization
* Flask
* HTML
* CSS
* Bootstrap
* SQLite
* Database Connectivity
* GitHub
* End-to-End Data Science Lifecycle

---

## 💡 Challenges and Solutions

### Data Preparation

**Challenge:** Raw data may contain missing, duplicate, or inconsistent records.

**Solution:** Data was inspected and cleaned before model training.

### Categorical Data

**Challenge:** Machine learning models require numerical representations of categorical variables.

**Solution:** Gender information was converted into a suitable numerical representation during preprocessing.

### Model Integration

**Challenge:** A trained machine learning model needs to be connected to a real application.

**Solution:** The trained model was integrated with Flask to accept user input and generate predictions.

### Database Integration

**Challenge:** Prediction-related information needs to be stored for later access.

**Solution:** SQLite was integrated with the Flask application for persistent data storage.

---

## 🚀 Future Enhancements

Future versions of the project can include:

* Testing multiple machine learning algorithms.
* Comparing Linear Regression with Decision Tree, Random Forest, KNN, and other regression models.
* Hyperparameter optimization.
* Improved feature engineering.
* Larger and more diverse datasets.
* Interactive data visualization.
* Advanced prediction history.
* Admin dashboard.
* REST API integration.
* Cloud deployment.
* Improved UI/UX.
* Automated model retraining.
* Model performance monitoring.

---

## 📚 Learning Outcomes

This project provided practical experience in developing a complete machine learning application.

Through this project, I gained hands-on experience in:

```text
Raw Data
   ↓
Data Cleaning
   ↓
Data Analysis
   ↓
Machine Learning
   ↓
Model Evaluation
   ↓
Model Integration
   ↓
Web Application
   ↓
Database
```

It helped bridge the gap between theoretical machine learning concepts and real-world application development.

---

## 👩‍💻 Author

### Vanisree A

**BCA — Data Science / Computer Applications**

Interested in:

* Data Science
* Machine Learning
* Python
* SQL
* Artificial Intelligence
* Data Analytics
* Web Application Development

---

## 📌 Project Summary

| Category             | Details                         |
| -------------------- | ------------------------------- |
| Project Name         | Height Estimation Model         |
| Domain               | Data Science / Machine Learning |
| Programming Language | Python                          |
| Algorithm            | Linear Regression               |
| Input Features       | Age, Gender, Weight             |
| Target               | Height                          |
| Backend              | Flask                           |
| Database             | SQLite                          |
| Frontend             | HTML, CSS, Bootstrap            |
| ML Libraries         | Pandas, NumPy, Scikit-learn     |
| Visualization        | Matplotlib, Seaborn             |
| Model Saving         | Joblib                          |
| R² Score             | 0.969                           |
| MAE                  | 3.95                            |
| MSE                  | 35.79                           |



This project is developed for **educational and portfolio purposes**.
