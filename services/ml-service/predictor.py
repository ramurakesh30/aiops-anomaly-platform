import joblib

import pandas as pd

model = joblib.load(
    "model.pkl"
)


def predict(
    cpu: float,
    memory: float,
    disk: float
):

    data = pd.DataFrame(

        [

            [

                cpu,
                memory,
                disk

            ]

        ],

        columns=[

            "cpu",
            "memory",
            "disk"

        ]

    )

    prediction = model.predict(
        data
    )

    score = model.decision_function(
        data
    )

    print(
        f"Prediction={prediction[0]}"
    )

    print(
        f"Score={score[0]}"
    )

    return {

        "anomaly":
        bool(prediction[0] == -1),

        "score":
        float(score[0])

    }