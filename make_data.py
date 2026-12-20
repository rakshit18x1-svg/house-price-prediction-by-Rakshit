# Dataset banane ka code (sirf ek baar chalana hai)
# Name: Rakshit Sharma | College: Parishkar College | ID: 288
import numpy as np
import pandas as pd

np.random.seed(42)
n = 300  # 300 ghar

area = np.random.randint(500, 3000, n)       # ghar ka size (sq ft)
bedrooms = np.random.randint(1, 5, n)        # kamre
bathrooms = np.random.randint(1, 4, n)       # bathroom
age = np.random.randint(0, 30, n)            # ghar kitna purana hai (saal)

# Price (lakh me): bada ghar = zyada price, purana ghar = kam price
price = (area * 0.04) + (bedrooms * 5) + (bathrooms * 3) - (age * 0.8) + 10
price = price + np.random.normal(0, 4, n)    # thoda random noise

df = pd.DataFrame({
    "area_sqft": area,
    "bedrooms": bedrooms,
    "bathrooms": bathrooms,
    "age_years": age,
    "price_lakh": price.round(2),
})
df.to_csv("house_data.csv", index=False)
print("house_data.csv ban gaya!")
