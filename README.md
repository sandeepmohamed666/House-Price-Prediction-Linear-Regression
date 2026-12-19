# 🏠 California Housing Price Prediction
### Machine Learning | Linear Regression | Streamlit Web Application

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Machine%20Learning-Linear%20Regression-orange" />
  <img src="https://img.shields.io/badge/Scikit--Learn-Model%20Training-F7931E?logo=scikitlearn&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-Completed-success" />
</p>

---

## 📌 Project Overview

This project focuses on developing and evaluating a **Linear Regression Machine Learning Model** to predict house prices using the California Housing Dataset.

It demonstrates an end-to-end machine learning workflow, covering data exploration, preprocessing, feature selection, model training, evaluation, and deployment through an interactive **Streamlit web application**.

Users can enter housing-related information and obtain predicted house values through a simple and user-friendly interface.

## 🎯 Project Objectives

- Understand the fundamentals of supervised machine learning.
- Perform Exploratory Data Analysis (EDA).
- Clean and preprocess housing data.
- Identify relevant features for prediction.
- Develop a Linear Regression model.
- Evaluate model performance using regression metrics.
- Save and reuse the trained model.
- Build an interactive house price prediction application using Streamlit.

## 📂 Project Structure

```text
California-Housing-Price-Prediction/
│
├── app.py                  # Streamlit prediction application
│
├── dataset/                # Dataset files
│
├── images/                 # Project visualizations and screenshots
│
├── model/                  # Trained model and preprocessing objects
│
├── notebooks/              # Jupyter notebooks and ML workflow
│
├── predicted_output/       # Generated prediction results
│
├── .gitignore              # Git ignored files
├── LICENSE                 # Project license
├── README.md               # Project documentation
└── requirements.txt        # Python dependencies
```

## 📊 Dataset Description

**Dataset:** California Housing Dataset

The dataset contains housing-related information collected from California census block groups.

It includes eight input features and one target variable.

| Feature | Description |
|---|---|
| MedInc | Median income |
| HouseAge | Median house age |
| AveRooms | Average number of rooms |
| AveBedrms | Average number of bedrooms |
| Population | Block group population |
| AveOccup | Average household occupancy |
| Latitude | Geographical latitude |
| Longitude | Geographical longitude |
| MedHouseVal | Median house value (target) |

**Target Variable:** `MedHouseVal`

The model uses the eight input features to estimate the median house value.

## ⚙️ Technologies & Tools

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine learning and model evaluation |
| Jupyter Notebook | Model development and experimentation |
| Streamlit | Interactive web application |
| Pickle | Model and object serialization |

## 🔄 Machine Learning Workflow

1. **Data Loading** – Import the California Housing Dataset.
2. **Exploratory Data Analysis** – Examine distributions, relationships, and patterns.
3. **Data Preprocessing** – Handle data quality issues and prepare features.
4. **Feature Selection** – Identify the input variables and prediction target.
5. **Train-Test Split** – Divide the dataset into training and testing sets.
6. **Model Training** – Train a Linear Regression model.
7. **Model Evaluation** – Evaluate predictions using regression performance metrics.
8. **Model Serialization** – Save the trained model for reuse.
9. **Application Development** – Integrate the model into a Streamlit application.
10. **Prediction** – Generate house price predictions using new input values.

## 📈 Model Evaluation

The model is evaluated using the following regression metrics:

| Evaluation Metric | Description |
|---|---|
| MAE | Mean Absolute Error |
| MSE | Mean Squared Error |
| RMSE | Root Mean Squared Error |
| R² Score | Coefficient of Determination |

These metrics help assess the accuracy of predictions and the overall performance of the Linear Regression model.

*Add your final verified evaluation scores here.*

## 📊 Visualizations

The `images/` directory contains visualizations generated during exploratory data analysis and model evaluation.

Examples include:

- Feature distribution plots
- Correlation heatmap
- Actual vs. Predicted values
- Residual analysis
- Model evaluation visualizations

## 🖥️ Streamlit Application

The project includes an interactive web application built using Streamlit.

**Application features:**

- User-friendly input interface
- Housing feature selection
- Real-time house value prediction
- Prediction results displayed in the application

### Run the Application

```bash
streamlit run app.py
```

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

### 2. Navigate to the Project Directory

```bash
cd YOUR_REPOSITORY
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate the environment:

**Windows**
```bash
venv\Scripts\activate
```

**Linux / macOS**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Launch the Application

```bash
streamlit run app.py
```

## 📦 Requirements

The project dependencies are listed in `requirements.txt`.

Install all required packages using:

```bash
pip install -r requirements.txt
```

## 📁 Prediction Output

The `predicted_output/` directory stores generated prediction results.

Example:

```text
predicted_output/
└── house_price_predictions.csv
```

## 💡 Key Learnings

- Understanding the end-to-end machine learning lifecycle.
- Applying Linear Regression to a real-world regression problem.
- Performing data preprocessing and feature analysis.
- Evaluating regression models using standard performance metrics.
- Saving and loading trained machine learning models.
- Deploying a machine learning model through Streamlit.

## 🔮 Future Improvements

- Experiment with advanced regression algorithms.
- Improve model performance through hyperparameter tuning.
- Implement cross-validation.
- Add interactive data visualizations.
- Enhance the Streamlit interface.
- Deploy the application to a cloud platform.

## ⚠️ Disclaimer

This project is developed for educational and machine learning practice purposes. Predictions are model-generated estimates based on the dataset and should not be considered actual property valuations.

## 👨‍💻 Author

**Sandeep Mohamed Kunju**

Data Analytics | Machine Learning | Artificial Intelligence

- 💼 [LinkedIn](https://www.linkedin.com/in/sandeep-mohamed-641080195/)
- 💻 [GitHub](https://github.com/sandeepmohamed666)
- 🌐 [Portfolio](https://sandeepmsite.wordpress.com/)

---

<p align="center">
  ⭐ If you find this project useful, consider giving it a star!
</p>

<p align="center">
  <b>Built with Python, Machine Learning & Streamlit ❤️</b>
</p>
