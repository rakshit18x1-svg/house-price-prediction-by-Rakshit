# 🏠 House Price Prediction using Machine Learning

**Name:** Rakshit Sharma
**College:** Parishkar College
**ID:** 288
**Course:** BCA (AI Specialization)

## Project kya hai?
Ye ek Machine Learning project hai jo ghar ki details (size, bedrooms, bathrooms, age) dekhkar uska **price predict** karta hai.

## Kyun banaya?
Ghar kharidne/bechne wale ko andaza lagana hota hai ki sahi price kya hai. ML ye kaam data dekhkar automatically kar sakta hai.

## Kaise kaam karta hai?
1. Data (`house_data.csv`) load hota hai - 300 gharon ki details
2. Data 80% training aur 20% testing me bantta hai
3. **Linear Regression** model training data se seekhta hai
4. Test data par prediction karke accuracy check hoti hai (R2 Score)
5. Naye ghar ka price predict kiya jata hai

## Algorithm: Linear Regression
Ye ek seedha formula seekhta hai:
`Price = (area x a) + (bedrooms x b) + (bathrooms x c) - (age x d) + constant`

## Libraries
- **pandas** - data padhne ke liye
- **scikit-learn** - ML model ke liye
- **matplotlib** - graph ke liye

## Kaise chalayein?
```
pip install -r requirements.txt
python make_data.py
python house_price_prediction.py
```

## Output
- R2 Score aur Average Error terminal me
- `result_graph.png` (Actual vs Predicted)
