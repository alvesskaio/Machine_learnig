import pandas as pd
import streamlit as st
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

DATA_PATH = "Datasets/iris/raw/Iris.csv"
FEATURES = ["SepalLengthCm", "SepalWidthCm", "PetalLengthCm", "PetalWidthCm"]


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


@st.cache_resource
def train_model(df):
    X = df[FEATURES]
    y = df["Species"]
    X_train, _, y_train, _ = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    model = LogisticRegression(max_iter=200)
    model.fit(X_train, y_train)
    return model


st.title("Iris — classificação de espécie")

df = load_data()
model = train_model(df)

st.subheader("Medidas da flor")
inputs = {}
cols = st.columns(2)
for i, feature in enumerate(FEATURES):
    col_data = df[feature]
    inputs[feature] = cols[i % 2].slider(
        feature,
        min_value=float(col_data.min()),
        max_value=float(col_data.max()),
        value=float(col_data.mean()),
    )

if st.button("Prever espécie"):
    X_input = pd.DataFrame([inputs])
    prediction = model.predict(X_input)[0]
    st.success(f"Espécie prevista: **{prediction}**")

st.subheader("Amostra do dataset")
st.dataframe(df.drop(columns=["Id"]).sample(10, random_state=42))
