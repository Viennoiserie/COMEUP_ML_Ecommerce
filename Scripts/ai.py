import os
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from prophet import Prophet
from sqlalchemy import create_engine
from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor

# region : Variables

PG_USER     = "postgres"
PG_PASSWORD = "1309"

PG_HOST     = "localhost"
PG_PORT     = "5432"

PG_DB       = "Sales_Data"

ENGINE = create_engine(f"postgresql://{PG_USER}:{PG_PASSWORD}@{PG_HOST}:{PG_PORT}/{PG_DB}")

MODEL_DIR = r"C:\Users\thoma\Documents\Thomas - SSD\Missions_ComeUP\Samantha\Models"
os.makedirs(MODEL_DIR, exist_ok=True)

# endregion

# region : Preparation des données

print("Chargement des ventes…")
df = pd.read_sql("SELECT order_date, quantity_ordered FROM sales", ENGINE)

df["order_date"] = pd.to_datetime(df["order_date"], format="%m/%d/%y %H:%M")
df["jour"] = df["order_date"].dt.date

daily = (df.groupby("jour")["quantity_ordered"]
           .sum()
           .reset_index()
           .rename(columns={"quantity_ordered": "quantite"}))

# endregion

# region : Entrainement des modèles

# region : Prophet

print("\nTraining Prophet…")

prophet_df = daily.rename(columns={"jour": "ds", "y": "quantite"})
prophet_df = prophet_df.rename(columns={"ds": "ds", "quantite": "y"})

prophet_model = Prophet()
prophet_model.fit(prophet_df)

future = prophet_model.make_future_dataframe(periods=30)
forecast = prophet_model.predict(future)

y_true = daily["quantite"].tail(30).values
y_pred_prophet = forecast["yhat"].tail(30).values

prophet_rmse = np.sqrt(mean_squared_error(y_true, y_pred_prophet))
prophet_mae  = mean_absolute_error(y_true, y_pred_prophet)
prophet_r2   = r2_score(y_true, y_pred_prophet)

# endregion

# region : Random Forest

print("\nTraining Random Forest…")

ml = daily.copy()
ml["jour"] = pd.to_datetime(ml["jour"])
ml["dow"]  = ml["jour"].dt.dayofweek
ml["month"] = ml["jour"].dt.month

X = ml[["dow", "month"]].values
y = ml["quantite"].values

X_train, X_test = X[:-30], X[-30:]
y_train, y_test = y[:-30], y[-30:]

rf = RandomForestRegressor(n_estimators=300, random_state=42)
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)

rf_rmse = np.sqrt(mean_squared_error(y_test, y_pred_rf))
rf_mae  = mean_absolute_error(y_test, y_pred_rf)
rf_r2   = r2_score(y_test, y_pred_rf)

# endregion

# region : Gradient Boosting

print("\nTraining Gradient Boosting…")

gb = GradientBoostingRegressor(n_estimators=300, random_state=42)
gb.fit(X_train, y_train)
y_pred_gb = gb.predict(X_test)

gb_rmse = np.sqrt(mean_squared_error(y_test, y_pred_gb))
gb_mae  = mean_absolute_error(y_test, y_pred_gb)
gb_r2   = r2_score(y_test, y_pred_gb)

# endregion

# region : Linear Regression

print("\nTraining Linear Regression…")

lr = LinearRegression()
lr.fit(X_train, y_train)
y_pred_lr = lr.predict(X_test)

lr_rmse = np.sqrt(mean_squared_error(y_test, y_pred_lr))
lr_mae  = mean_absolute_error(y_test, y_pred_lr)
lr_r2   = r2_score(y_test, y_pred_lr)

# endregion

# region : KNN

print("\nTraining KNN…")

knn = KNeighborsRegressor(n_neighbors=5)
knn.fit(X_train, y_train)
y_pred_knn = knn.predict(X_test)

knn_rmse = np.sqrt(mean_squared_error(y_test, y_pred_knn))
knn_mae  = mean_absolute_error(y_test, y_pred_knn)
knn_r2   = r2_score(y_test, y_pred_knn)

# endregion

# endregion

# region : Analyse et export

metrics = {"Prophet":         {"RMSE": round(prophet_rmse, 2), "MAE": round(prophet_mae, 2), "R2": round(prophet_r2, 2)},
           "RandomForest":    {"RMSE": round(rf_rmse, 2),      "MAE": round(rf_mae, 2),      "R2": round(rf_r2, 2)},
           "GradientBoosting":{"RMSE": round(gb_rmse, 2),      "MAE": round(gb_mae, 2),      "R2": round(gb_r2, 2)},
           "LinearRegression":{"RMSE": round(lr_rmse, 2),      "MAE": round(lr_mae, 2),      "R2": round(lr_r2, 2)},
           "KNN":             {"RMSE": round(knn_rmse, 2),     "MAE": round(knn_mae, 2),     "R2": round(knn_r2, 2)}}

print("\nRésultats des modèles :")

for model, vals in metrics.items():
    print(f"{model} → RMSE: {vals['RMSE']} | MAE: {vals['MAE']} | R²: {vals['R2']}")

# Choix du meilleur modèle selon RMSE
best_model_name = min(metrics, key=lambda k: metrics[k]["RMSE"])

models_dict = {"Prophet": prophet_model,
               "RandomForest": rf,
               "GradientBoosting": gb,
               "LinearRegression": lr,
               "KNN": knn}

best_model = models_dict[best_model_name]

# Sauvegarde du meilleur modèle
model_path = os.path.join(MODEL_DIR, f"{best_model_name}.pkl")
joblib.dump(best_model, model_path)

print(f"\nMeilleur modèle : {best_model_name}")
print(f"Modèle sauvegardé ici : {model_path}")

# endregion

# region : Graphique

plt.figure(figsize=(12, 6))
plt.plot(daily["jour"], daily["quantite"], label="Historique")
plt.plot(forecast["ds"], forecast["yhat"], label="Prévision Prophet")

plt.title("Quantité de commandes – Historique & Prévision Prophet")
plt.xlabel("Date")

plt.ylabel("Quantité")
plt.legend()

plt.tight_layout()
plt.show()

# endregion
