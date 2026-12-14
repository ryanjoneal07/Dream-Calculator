from sklearn.ensemble import RandomForestRegressor
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.model_selection import GridSearchCV
import sqlite3
import pandas as pd
from db import ask_data

import warnings
warnings.filterwarnings("ignore")


DB = "dreams.db"

def featurize(input_df):
    #Time:
    input_df["day"] = pd.to_datetime(input_df["day"])
    input_df["dayOfWeek"] = input_df["day"].dt.dayofweek
    input_df["month"] = input_df["day"].dt.month
    input_df["dayOfYear"] = input_df["day"].dt.dayofyear
    input_df["isWeekend"] = (input_df["dayOfWeek"] >= 5).astype(int)
    input_df = input_df.drop(columns="day")

    return input_df


def describe_data():
    con = sqlite3.connect(DB)

    cur = con.cursor()
    cur.execute("SELECT COUNT(*) FROM dreams")
    count = cur.fetchone()[0]
    if count < 5:
        print("You need 5 entries before we can even begin to guess your dreams!\n")
        return
    
    df = pd.read_sql_query("SELECT * FROM dreams", con)
    con.close()

    regressionTargets = ["vividness", "lucidity", "newness", "peacefulness"]
    classificationTargets = ["location"]
    features = [
        "dayStress", "foodQuality", "dayActivity", "screenTime", "daysToBigEvent",
        "isWeekend", "dayOfWeek", "month", "dayOfYear",
    ]

    PARAM_GRID = {
        "n_estimators": [100, 200, 300],
        "min_samples_leaf": [1, 3, 5],
        "max_features": [0.5, 0.7, 1.0],
    }

    #featurize
    df = featurize(df)
    #X to use for training
    X = df[features]

    #data to predict
    test_data = ask_data(True)
    df_to_predict = pd.DataFrame([test_data])
    #featurize
    df_to_predict = featurize(df_to_predict)
    df_to_predict = df_to_predict[X.columns]

    #print(list(X.columns))
    #print(list(df_to_predict.columns))

    for target in regressionTargets:
        y = df[target]

        search = GridSearchCV(
            RandomForestRegressor(random_state=77777),
            PARAM_GRID,
            cv=5,
            scoring="neg_mean_absolute_error"
        )
        search.fit(X, y)

        prediction = search.best_estimator_.predict(df_to_predict)
        print(target + ": " + str(prediction[0]))

    for target in classificationTargets:
        y = df[target]

        model = RandomForestClassifier(random_state=77777, n_estimators=200, min_samples_leaf=1)
        model.fit(X, y)

        prediction = model.predict(df_to_predict)
        print(target + ": " + str(prediction[0]))
