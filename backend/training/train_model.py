
import os
import numpy as np
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.cluster import KMeans
from sklearn.metrics import mean_absolute_error, accuracy_score
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# # Create directories
# os.makedirs("data", exist_ok=True)
# os.makedirs("models", exist_ok=True)

# Generate sample dataset
np.random.seed(42)

records = 1000

distance = np.random.uniform(1, 30, records)
weight = np.random.uniform(0.5, 50, records)

vehicle = np.random.choice(
    ["bike", "auto", "van"],
    records
)

traffic = np.random.choice(
    ["low", "medium", "high"],
    records
)

weather = np.random.choice(
    ["clear", "rainy"],
    records
)

vehicle_factor = pd.Series(vehicle).map({
    "bike": 1.0,
    "auto": 1.15,
    "van": 1.30
}).to_numpy()

traffic_factor = pd.Series(traffic).map({
    "low": 1.0,
    "medium": 1.25,
    "high": 1.6
}).to_numpy()

weather_factor = pd.Series(weather).map({
    "clear": 1.0,
    "rainy": 1.3
}).to_numpy()

# Generate target values
delivery_time = (
    8
    + distance * 2
    + weight * 0.25
    * vehicle_factor
    * traffic_factor
    * weather_factor
    + np.random.normal(0, 3, records)
)

delivery_cost = (
    20
    + distance * 5
    + weight * 1.5
    + (vehicle == "auto") * 15
    + (vehicle == "van") * 30
    + np.random.normal(0, 5, records)
)

is_delayed = (delivery_time > 60).astype(int)

# Create DataFrame
df = pd.DataFrame({
    "distance": distance,
    "weight": weight,
    "vehicle": vehicle,
    "traffic": traffic,
    "weather": weather,
    "delivery_time": delivery_time,
    "delivery_cost": delivery_cost,
    "is_delayed": is_delayed
})

# Save dataset
df.to_csv("data/delivery_data.csv", index=False)

print("Dataset generated successfully!")
print(df.head())


# Define input features
features = [
    "distance",
    "weight",
    "vehicle",
    "traffic",
    "weather"
]

X = df[features]

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            ["vehicle", "traffic", "weather"]
        )
    ],
    remainder="passthrough"
)

# Common training function
def train_regression_model(target, model_name):

    y = df[target]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42
    )

    model = Pipeline([
        ("preprocessor", preprocessor),
        ("regressor", RandomForestRegressor(
            n_estimators=100,
            random_state=42
        ))
    ])

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)

    print(model_name, "MAE:", round(mae, 2))

    joblib.dump(model, f"models/{model_name}_model.pkl")

    return model

# Train delivery time model
time_model = train_regression_model(
    "delivery_time", "time"
)

# Train delivery cost model
cost_model = train_regression_model(
    "delivery_cost", "cost"
)

# Train classification model
y = df["is_delayed"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

delay_model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42
    ))
])

delay_model.fit(X_train, y_train)

delay_predictions = delay_model.predict(X_test)

print(
    "Delay accuracy:",
    accuracy_score(y_test, delay_predictions)
)

joblib.dump(delay_model, "models/delay_model.pkl")

# Train clustering model
cluster_features = df[["distance", "weight"]]

scaler = StandardScaler()

scaled_data = scaler.fit_transform(cluster_features)

kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

kmeans.fit(scaled_data)

joblib.dump(
    {
        "scaler": scaler,
        "model": kmeans
    },
    "models/cluster_model.pkl"
)

print("All ML models trained and saved successfully!")