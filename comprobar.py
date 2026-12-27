"""¿Hay algo que aprender en estos datos? Tres preguntas que me faltaron en la práctica.

    pip install -r requirements.txt
    python comprobar.py

1. ¿Cuánto acierta quien contesta siempre lo mismo?
2. ¿Y un modelo entrenado con las respuestas barajadas al azar?
3. ¿Alguna columna, también las que quité, tiene relación con la respuesta?
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency, kruskal
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

datos = pd.read_csv(Path(__file__).resolve().parent / "data" / "cybersecurity_attacks.csv")
respuesta = datos["Action Taken"]


def prepara():
    """La misma preparación que en los cuadernos: 14 columnas, todas en números."""
    fuera = ["Timestamp", "Source IP Address", "Destination IP Address", "Payload Data", "User Information", "Device Information",
             "Geo-location Data", "Proxy Information", "Firewall Logs", "IDS/IPS Alerts", "Action Taken"]
    X = datos.drop(columns=fuera)
    for columna in ("Malware Indicators", "Alerts/Warnings"):
        X[columna] = X[columna].notnull().astype(int)
    for columna in X.columns:
        if not pd.api.types.is_numeric_dtype(X[columna]):
            X[columna] = LabelEncoder().fit_transform(X[columna])
    return X.values


def modelos():
    X, y = prepara(), LabelEncoder().fit_transform(respuesta)
    X_visto, X_nuevo, y_visto, y_nuevo = train_test_split(X, y, test_size=0.2, random_state=0, stratify=y)
    barajadas = np.random.default_rng(0).permutation(y_visto)
    lista = [
        ("Contestar siempre lo mismo", DummyClassifier(strategy="most_frequent"), y_visto),
        ("KNN, 2 vecinos", make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=2)), y_visto),
        ("Regresión logística", make_pipeline(StandardScaler(), LogisticRegression()), y_visto),
        ("Árbol, 5 niveles", DecisionTreeClassifier(max_depth=5, random_state=42), y_visto),
        ("Random Forest, 110 árboles", RandomForestClassifier(n_estimators=110, random_state=0, n_jobs=-1), y_visto),
        ("  con respuestas barajadas", RandomForestClassifier(n_estimators=110, random_state=0, n_jobs=-1), barajadas),
    ]
    print(f"{'':<28}{'ya vistas':>10}{'nuevas':>9}")
    for nombre, modelo, y_estudio in lista:
        modelo.fit(X_visto, y_estudio)
        print(f"{nombre:<28}{modelo.score(X_visto, y_estudio):>10.1%}{modelo.score(X_nuevo, y_nuevo):>9.1%}")


def columnas():
    """Una prueba de relación por columna. Con tantas pruebas, el límite de siempre (0,05) hay que repartirlo."""
    fecha = pd.to_datetime(datos["Timestamp"])
    grupos = {c: datos[c] for c in ("Protocol", "Packet Type", "Traffic Type", "Attack Type", "Attack Signature", "Severity Level", "Network Segment", "Log Source")}
    grupos |= {c: datos[c].notnull() for c in ("Malware Indicators", "Alerts/Warnings", "Proxy Information", "Firewall Logs", "IDS/IPS Alerts")}
    grupos |= {"hora": fecha.dt.hour, "mes": fecha.dt.month, "año": fecha.dt.year, "lugar": datos["Geo-location Data"].str.split(", ").str[-1],
               "red de origen": datos["Source IP Address"].str.split(".").str[0], "red de destino": datos["Destination IP Address"].str.split(".").str[0]}
    numeros = {c: datos[c] for c in ("Source Port", "Destination Port", "Packet Length", "Anomaly Scores")}
    numeros["largo del texto"] = datos["Payload Data"].str.len()
    p = {c: chi2_contingency(pd.crosstab(v, respuesta)).pvalue for c, v in grupos.items()}
    p |= {c: kruskal(*[v[respuesta == r] for r in respuesta.unique()]).pvalue for c, v in numeros.items()}
    limite, mejor = 0.05 / len(p), min(p, key=p.get)
    print(f"Columnas y datos derivados que he mirado: {len(p)}")
    print(f"Con relación con la respuesta:            {sum(v < limite for v in p.values())}")
    print(f"La que más se acerca:                     {mejor}, p = {p[mejor]:.3f} (el límite es {limite:.4f})")


if __name__ == "__main__":
    print("Aciertos con incidencias ya vistas y con incidencias nuevas\n")
    modelos()
    print()
    columnas()
