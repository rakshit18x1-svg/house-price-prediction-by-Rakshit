# 🏠 House Price Prediction using Machine Learning

**Name:** Rakshit Sharma
**College:** Parishkar College
**ID:** 288
**Course:** BCA (AI Specialization)

## What is this project?
This is a Machine Learning project that predicts the **price of a house** based on its details: size, number of bedrooms, number of bathrooms and age.

## Why was it built?
Buyers and sellers need an idea of a fair price for a house. Machine Learning can learn this from past data and estimate the price automatically.

## How does it work?
1. The data (`house_data.csv`) containing 300 houses is loaded.
2. The data is split into 80% training data and 20% testing data.
3. A **Linear Regression** model learns from the training data.
4. The model predicts prices for the test data and its accuracy is checked (R2 Score).
5. Finally, the price of a new house is predicted.

## Algorithm: Linear Regression
The model learns a simple formula:

`Price = (area x a) + (bedrooms x b) + (bathrooms x c) - (age x d) + constant`

## Libraries Used
- **pandas**: to read and handle data
- **scikit-learn**: to build the ML model
- **matplotlib**: to draw the graph

## Results
- R2 Score: about 0.98 (very close to 1, so the model is accurate)
- Average error: about 3 lakh
- Note: the dataset is synthetic (created for this project), not real-world data.

## How to Run
```
pip install -r requirements.txt
python make_data.py
python house_price_prediction.py
```

## Output
- R2 Score and average error in the terminal
- `result_graph.png` (Actual vs Predicted prices)
