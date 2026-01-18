import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler,OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression,Ridge
from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import mean_squared_error,r2_score,mean_absolute_error

import warnings
warnings.filterwarnings("ignore")
import pickle

df = pd.read_csv("D:\\Machine Learning 1 Year Challenge\\Test\\bangladesh_student_performance_2018.csv")

df.drop(["date"],inplace=True,axis=1)
X=df.drop(['hsc_result'],axis=1)
y=df['hsc_result']

num_cols = X.select_dtypes(include=["int64", "float64"]).columns
cat_cols = X.select_dtypes(include=["object", "category"]).columns


#Pipline
#For numeric column Pipeline
numeric_transformer=Pipeline(
    steps=[
        ("imputer",SimpleImputer(strategy="median")),
         ("scaler", StandardScaler())

    ])
#Categorical Column Pipeline
Categorical_transformer=Pipeline(
    steps=[
        ("imputer",SimpleImputer(strategy='most_frequent')),
        ("encoder",OneHotEncoder(handle_unknown='ignore'))
    ]
)
#Column Transformer
preprocessor=ColumnTransformer(
    transformers=[
        ('num',numeric_transformer,num_cols),
        ('cat',Categorical_transformer,cat_cols)
    ]
)
Model_rf=RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    max_depth=10,
    min_samples_split=2,
    n_jobs=-1
)

print("Hello")

from sklearn.model_selection import cross_val_score
rf_pipe=Pipeline(
    [
        ("preprocessor",preprocessor),
        ("model",RandomForestRegressor(n_estimators=100,random_state=42))
    ]
)

from sklearn.model_selection import train_test_split
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)

rf_pipe.fit(X_train,y_train)
y_pred=rf_pipe.predict(X_test)

print("Mean Absolute Error",mean_absolute_error(y_test,y_pred))
print("Mean Squared Error",mean_squared_error(y_test,y_pred))
print("Root Mean Squared Error",np.sqrt(mean_squared_error(y_test,y_pred)))
#5 Fold Cross Validation
CV_score=cross_val_score(rf_pipe,X_train,y_train,cv=5,scoring="neg_mean_squared_error")
CV_rmse=np.sqrt(-CV_score)
print(CV_rmse)

with open("RandomForest_Model.pkl","wb") as f:
    pickle.dump(rf_pipe,f)

print("Random Forest Model Trained Successfully")