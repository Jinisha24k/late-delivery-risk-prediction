# Late Delivery Risk Prediction

## About the Project
This project is based on predicting late delivery risk in global supply chain operations using Machine Learning.

The main aim is to predict whether an order is at risk of late delivery based on different order, product, customer, shipping and location details.

I have used a Random Forest Classifier to make predictions and Streamlit to create an interactive dashboard.

## Live Demo

Try the application here:

[Late Delivery Risk Prediction – Live App](https://late-delivery-risk-prediction-s3p3eokeqwgz9sua8mpcdn.streamlit.app/)


## Project Objectives
- Predict late delivery risk.
- Understand patterns related to late deliveries.
- Analyze the dataset and its features.
- Compare different Machine Learning models.
- Build a dashboard for making predictions.

## Dataset
- Dataset Name: APL Logistics Dataset
- Total Records: 180,519
- Total Columns: 40
- Target Column: `Late_delivery_risk`

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Jupyter Notebook

## Project Structure

late_delivery_risk_prediction/
│
├── models/
│   ├── late_delivery_rf_model_final.pkl
│   └── preprocessor.pkl
│
├── notebooks/
│   ├── 01_Data_Exploration.ipynb
│   └── 02_Data_Preprocessing.ipynb
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore


## Models Used
I experimented with different Machine Learning models:

- Logistic Regression
- Random Forest
- HistGradientBoosting
- Feature Engineered Random Forest
- Random Forest Without Geographic Features
- Tuned Random Forest

## Final Model Performance

The original Random Forest model was selected as the final model.

| Metric | Score |
|---|---:|
| Accuracy | 69.72% |
| Precision | 75.22% |
| Recall | 66.75% |
| F1 Score | 70.73% |
| ROC-AUC | 76.68% |

## Model Selection

Different Machine Learning models were evaluated using Accuracy, Precision, Recall, F1 Score and ROC-AUC.

The Original Random Forest model was selected as the final model because it achieved the highest Recall and F1 Score among the evaluated models.

This model provides a balance between identifying late delivery risks and overall prediction performance.

## Dashboard Features
- Enter order details.
- Predict late delivery risk.
- View prediction probability.
- Input validation.
- Generate a new prediction.

## How to Run

## How to Run Locally

1. Clone the repository:

```bash
git clone https://github.com/Jinisha24k/late-delivery-risk-prediction.git
```

2. Navigate to the project folder:

```bash
cd late-delivery-risk-prediction
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment (Windows):

```bash
.venv\Scripts\activate
```

5. Install the required libraries:

```bash
pip install -r requirements.txt
```

6.Run the Streamlit application:

```bash
streamlit run app.py
```

## Project Limitations
- Predictions are not guaranteed delivery outcomes.
- Model performance can be improved further.
- Prediction depends on the details entered by the user.