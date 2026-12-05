import os
import joblib
import pandas as pd
from django.conf import settings


# LOAD TRAINED MODELS


MODEL_DIR = os.path.join(
    settings.BASE_DIR,
    "models"
)

model1 = joblib.load(
    os.path.join(
        MODEL_DIR,
        "failure_prediction_pipeline.pkl"
    )
)

model2 = joblib.load(
    os.path.join(
        MODEL_DIR,
        "failure_type_model.pkl"
    )
)


# PREDICTION FUNCTION


def predict_machine_failure(
    machine_type,
    air_temperature,
    process_temperature,
    rotational_speed,
    torque,
    tool_wear
):

    # Create input dataframe


    input_data = pd.DataFrame({
        "Type": [machine_type],
        "Air temperature [K]": [air_temperature],
        "Process temperature [K]": [process_temperature],
        "Rotational speed [rpm]": [rotational_speed],
        "Torque [Nm]": [torque],
        "Tool wear [min]": [tool_wear]
    })


    # MODEL 1
    # Failure / No Failure


    failure_prediction = model1.predict(
        input_data
    )[0]


    # No failure


    if failure_prediction == 0:

        return {
            "failure": False,
            "failure_type": "No Failure"
        }


    # MODEL 2 FEATURE ENGINEERING


    model2_input = input_data.copy()


    model2_input["Temperature Difference"] = (
        model2_input["Process temperature [K]"]
        - model2_input["Air temperature [K]"]
    )


    model2_input["Mechanical Power"] = (
        model2_input["Torque [Nm]"]
        * model2_input["Rotational speed [rpm]"]
    )


    model2_input["Torque_per_RPM"] = (
        model2_input["Torque [Nm]"]
        / (
            model2_input["Rotational speed [rpm]"]
            + 1
        )
    )


    # Encode machine type

    model2_input = pd.get_dummies(
        model2_input,
        columns=["Type"],
        drop_first=True
    )


    # Match Model 2 training features

    

    features = joblib.load(
        os.path.join(
            MODEL_DIR,
            "model_features.pkl"
        )
    )


    model2_input = model2_input.reindex(
        columns=features["model2_features"],
        fill_value=False
    )


    # MODEL 2
    # Failure Type


    failure_type = model2.predict(
        model2_input
    )[0]


    return {
        "failure": True,
        "failure_type": failure_type
    }






