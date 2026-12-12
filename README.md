# Late Delivery Risk Prediction

## About the Project
This project is based on predicting late delivery risk in global supply chain operations using Machine Learning.

The main aim is to predict whether an order is at risk of late delivery based on different order, product, customer, shipping and location details.

I have used a Random Forest Classifier to make predictions and Streamlit to create an interactive dashboard.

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

## Dashboard Features
- Enter order details.
- Predict late delivery risk.
- View prediction probability.
- Input validation.
- Generate a new prediction.

## How to Run

1. Clone this repository.
2. Install the required libraries.
3. Run the following command:

```bash
streamlit run app.py
```

## Project Limitations
- Predictions are not guaranteed delivery outcomes.
- Model performance can be improved further.
- Prediction depends on the details entered by the user.