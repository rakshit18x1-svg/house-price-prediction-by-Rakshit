# ==========================================
# House Price Prediction using Machine Learning
# Name    : Rakshit Sharma
# College : Parishkar College
# ID      : 288
# ==========================================

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error

# Step 1: Data load karo
df = pd.read_csv("house_data.csv")
print("Data ke pehle 5 rows:")
print(df.head())

# Step 2: Input (X) aur Output (y) alag karo
X = df[["area_sqft", "bedrooms", "bathrooms", "age_years"]]  # input
y = df["price_lakh"]                                          # jo predict karna hai

# Step 3: Data ko train (80%) aur test (20%) me todo
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Step 4: Model banao aur train karo
model = LinearRegression()
model.fit(X_train, y_train)

# Step 5: Test data par prediction karo
y_pred = model.predict(X_test)

# Step 6: Model kitna accha hai check karo
print("\nR2 Score :", round(r2_score(y_test, y_pred), 3), "(1 ke jitna paas, utna accha)")
print("Average Error :", round(mean_absolute_error(y_test, y_pred), 2), "lakh")

# Step 7: Graph banao (Actual vs Predicted)
plt.scatter(y_test, y_pred, color="blue")
plt.plot([y.min(), y.max()], [y.min(), y.max()], color="red")
plt.xlabel("Actual Price (lakh)")
plt.ylabel("Predicted Price (lakh)")
plt.title("House Price Prediction - Rakshit Sharma (ID 288)")
plt.savefig("result_graph.png")
print("Graph save ho gaya: result_graph.png")

# Step 8: Naye ghar ka price predict karo
new_house = pd.DataFrame([[1500, 3, 2, 5]],
                         columns=["area_sqft", "bedrooms", "bathrooms", "age_years"])
price = model.predict(new_house)[0]
print("\nNaya ghar (1500 sqft, 3 BHK, 2 bath, 5 saal purana)")
print("Predicted Price:", round(price, 2), "lakh")
