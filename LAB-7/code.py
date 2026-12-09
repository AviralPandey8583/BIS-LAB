
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler
from gplearn.genetic import SymbolicRegressor

# 1. Create sample house price dataset
data = {
    'Area': [1000, 1200, 1500, 1800, 2000,
             2200, 2500, 2800, 3000, 3200,
             3500, 3800, 4000, 4200, 4500],
    'Bedrooms': [2, 2, 3, 3, 3, 3, 4, 4, 4, 4,
                 4, 5, 5, 5, 5],
    'Bathrooms': [1, 2, 2, 2, 3, 3, 3, 3, 3, 4,
                  4, 4, 4, 4, 5],
    'Age': [10, 8, 5, 7, 4, 6, 3, 5, 2, 4,
            3, 2, 1, 2, 1],
    'Price': [35, 40, 55, 60, 70, 75, 85, 90,
              100, 110, 120, 130, 140, 150, 160]
}

df = pd.DataFrame(data)

# 2. Separate input and output
X = df[['Area', 'Bedrooms', 'Bathrooms', 'Age']]
y = df['Price']

# 3. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Normalize input features
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# 5. Create GEP-like symbolic regression model
model = SymbolicRegressor(
    population_size=500,
    generations=30,
    tournament_size=20,
    stopping_criteria=0.01,
    const_range=(-1, 1),
    init_depth=(2, 5),
    function_set=['add', 'sub', 'mul', 'div'],
    metric='mean absolute error',
    parsimony_coefficient=0.001,
    random_state=42,
    verbose=1
)

# 6. Train model
model.fit(X_train, y_train)

# 7. Predict house prices
y_pred = model.predict(X_test)

# 8. Evaluate model
print("Mean Absolute Error:",
      mean_absolute_error(y_test, y_pred))

print("Mean Squared Error:",
      mean_squared_error(y_test, y_pred))

print("R2 Score:",
      r2_score(y_test, y_pred))

# 9. Display generated mathematical equation
print("\nGenerated Prediction Equation:")
print(model._program)

# 10. Compare actual and predicted prices
results = pd.DataFrame({
    'Actual Price': y_test.values,
    'Predicted Price': y_pred
})

print("\nPrediction Results:")
print(results)

# 11. Plot results
plt.scatter(y_test, y_pred, color='blue')
plt.xlabel("Actual House Price")
plt.ylabel("Predicted House Price")
plt.title("GEP-based House Price Prediction")
plt.grid(True)
plt.show()

