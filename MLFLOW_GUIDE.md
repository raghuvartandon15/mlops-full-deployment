# MLflow Integration Guide for Your Titanic Notebook

## Why Use MLflow?

✅ **Track Experiments**: Compare different models with different parameters  
✅ **Store Models & Artifacts**: Save scalers, encoders, preprocessors alongside models  
✅ **Version Control**: Keep history of all runs and their results  
✅ **Reproducibility**: Log everything needed to recreate results  
✅ **Model Registry**: Deploy and manage production models  

---

## Quick Setup (3 steps)

### 1. Install MLflow
```bash
pip install mlflow
```

### 2. Basic Template for Your Notebook
```python
import mlflow
import mlflow.sklearn

# Set experiment name
mlflow.set_experiment("Titanic-Survival-Prediction")

# Wrap your model training in a run
with mlflow.start_run(run_name="LogisticRegression-v1"):
    # Train model
    model.fit(X_train, y_train)
    
    # Log parameters (hyperparameters)
    mlflow.log_param("model_type", "LogisticRegression")
    mlflow.log_param("max_iter", 1000)
    
    # Log metrics (results)
    mlflow.log_metric("accuracy", accuracy)
    mlflow.log_metric("f1_score", f1)
    
    # Save model & artifacts (scaler, encoder, etc.)
    mlflow.sklearn.log_model(model, "model")
    mlflow.log_artifact("scaler.pkl")  # Your fitted scaler
```

### 3. View Results
```bash
mlflow ui
```
Then open http://localhost:5000 in your browser

---

## What You Can Store

| Item | How to Store |
|------|--------------|
| **Sklearn Model** | `mlflow.sklearn.log_model(model, "model")` |
| **Metrics** | `mlflow.log_metric("accuracy", 0.85)` |
| **Parameters** | `mlflow.log_param("batch_size", 32)` |
| **Scaler (StandardScaler, etc.)** | `mlflow.log_artifact("scaler.pkl")` |
| **Encoder (LabelEncoder, etc.)** | `mlflow.log_artifact("encoder.pkl")` |
| **Plot/Image** | `mlflow.log_artifact("confusion_matrix.png")` |
| **CSV/Data** | `mlflow.log_artifact("predictions.csv")` |

---

## Example: Save Scaler and Encoder

```python
import pickle

# After fitting your scaler and encoder
with open("scaler.pkl", "wb") as f:
    pickle.dump(scaler, f)

with open("encoder.pkl", "wb") as f:
    pickle.dump(label_encoder, f)

# Log them with MLflow
with mlflow.start_run():
    mlflow.sklearn.log_model(model, "model")
    mlflow.log_artifact("scaler.pkl", "preprocessing")
    mlflow.log_artifact("encoder.pkl", "preprocessing")
```

---

## How to Load Later

```python
import mlflow
import pickle

# Load from MLflow
client = mlflow.MlflowClient()
run_id = "your_run_id"

# Download artifact
local_path = client.download_artifacts(run_id, "preprocessing/scaler.pkl")
with open(local_path, "rb") as f:
    scaler = pickle.load(f)

# Load model
model = mlflow.sklearn.load_model(f"runs:/{run_id}/model")
```

---

## Pro Tips

1. **Use run_name** for easy identification: `mlflow.start_run(run_name="RF-100trees")`
2. **Organize artifacts** in folders: `mlflow.log_artifact(path, "preprocessing")`
3. **Log plots** for visualization: `mlflow.log_artifact("confusion_matrix.png")`
4. **Compare runs** side-by-side in the UI
5. **Tag best runs**: Right-click run in UI and mark as "favorite"

---

## Next Steps

1. Wrap your existing code in `mlflow.start_run()`
2. Add `mlflow.log_param()` and `mlflow.log_metric()` calls
3. Save your scaler/encoder with `mlflow.log_artifact()`
4. Run `mlflow ui` to see everything tracked
5. Try different hyperparameters and compare results!
