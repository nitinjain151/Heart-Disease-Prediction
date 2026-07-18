# ❤️ Heart Disease Prediction using Machine Learning

## 📌 Project Overview

This project predicts whether a patient is at risk of heart disease using machine learning techniques.

Multiple machine learning algorithms were trained and compared, including Logistic Regression, Decision Tree, K-Nearest Neighbors (KNN), and Random Forest. Based on the evaluation results, Random Forest was selected as the final model.

The project also includes a Streamlit web application where users can enter patient information and receive a prediction.

---

# ❤️ Heart Disease Prediction using Machine Learning

## 📌 Project Overview

This project predicts whether a patient is at risk of heart disease using machine learning techniques.

Multiple machine learning algorithms were trained and compared, including Logistic Regression, Decision Tree, K-Nearest Neighbors (KNN), and Random Forest. Based on the evaluation results, Random Forest was selected as the final model.

The project also includes a Streamlit web application where users can enter patient information and receive a prediction.

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

## 📊 Dataset

This project uses the Heart Disease Dataset, which contains medical information about patients.

### Features

- Age
- Sex
- Chest Pain Type
- Resting Blood Pressure
- Cholesterol
- Fasting Blood Sugar
- Resting ECG
- Maximum Heart Rate
- Exercise-Induced Angina
- Old Peak
- Slope
- Number of Major Vessels
- Thal

### Target Variable

- **0** → No Heart Disease
- **1** → Heart Disease

## 📈 Model Performance

The following machine learning models were trained and evaluated on the Heart Disease dataset.

 Model                       Accuracy 
 Logistic Regression         79.00%
 K-Nearest Neighbors (KNN)   73.10% 
 Decision Tree               98.54% 
 Random Forest               98.54% 

**Final Model:** Random Forest Classifier
#Random Forest was selected as the final model because it is generally more robust and less prone to overfitting than a single decision tree.

## 🖼️ Application Screenshots

### Home Page

![Home Page](assets/home.png)

---

### Low Risk Prediction

![Low Risk](assets/low_risk.png)

---

### High Risk Prediction

![High Risk](assets/high_risk.png)

---

### Feature Importance

![Feature Importance](assets/feature_importance.png)

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Heart-Disease-Prediction.git
```

### 2. Navigate to the project folder

```bash
cd Heart-Disease-Prediction
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

## 🚀 Future Improvements

- Improve model performance using hyperparameter tuning.
- Add more medical datasets for better generalization.
- Deploy the application online using Streamlit Community Cloud.
- Add user authentication and patient history.
- Include explainable AI techniques such as SHAP values.

## 🚀 Future Improvements

- Improve model performance using hyperparameter tuning.
- Add more medical datasets for better generalization.
- Deploy the application online using Streamlit Community Cloud.
- Add user authentication and patient history.
- Include explainable AI techniques such as SHAP values.

## 👨‍💻 Author

**Nitin**

Machine Learning Enthusiast

If you found this project useful, feel free to ⭐ the repository.