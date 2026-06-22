import joblib
import numpy as np
import pandas as pd

from sklearn.ensemble import IsolationForest

np.random.seed(42)

normal_cpu = np.random.normal(
    50,
    10,
    500
)

normal_memory = np.random.normal(
    60,
    10,
    500
)

normal_disk = np.random.normal(
    40,
    10,
    500
)

training_data = pd.DataFrame({

    "cpu":
    normal_cpu,

    "memory":
    normal_memory,

    "disk":
    normal_disk

})

model = IsolationForest(

    contamination=0.05,

    random_state=42

)

model.fit(
    training_data
)

joblib.dump(
    model,
    "model.pkl"
)

print(
    "Model saved"
)