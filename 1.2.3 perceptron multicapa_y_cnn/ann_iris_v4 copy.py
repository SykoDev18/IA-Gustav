'''
    Ejemplo para la clase: hold-out y gráficas para interpretar sobreajuste.
    Ahora permite entrenar con Iris o con un CSV arbitrario y se adapta al nuevo dataset.

    Mejoras:
    - Carga CSV con pandas, auto-detecta columna objetivo o se pasa por parámetro.
    - One-Hot de etiquetas y get_dummies para variables categóricas en X.
    - Escalado solo con datos de entrenamiento (sin fuga de datos).
    - Arquitectura dinámica (input_dim y nº clases según dataset).
'''
import os
import argparse
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from itertools import cycle

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler, LabelEncoder
from sklearn.metrics import roc_curve, auc

from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import Dense
from tensorflow.keras.optimizers import SGD
from tensorflow.keras.callbacks import EarlyStopping


def infer_target_column(df: pd.DataFrame):
    candidates = [
        "target", "label", "class", "species", "variety", "diagnosis", "Outcome"
    ]
    lower_map = {c.lower(): c for c in df.columns}
    for name in candidates:
        if name.lower() in lower_map:
            return lower_map[name.lower()]
    # si no encuentra, toma la última columna
    return df.columns[-1]


def load_from_csv(csv_path: str, target: str | int | None = None, sep: str = ","):
    df = pd.read_csv(csv_path, sep=sep)
    if df.empty:
        raise ValueError("El CSV está vacío.")

    # Seleccionar columna objetivo
    if target is None:
        target_col = infer_target_column(df)
    else:
        if isinstance(target, int):
            target_col = df.columns[target]
        else:
            if target not in df.columns:
                raise ValueError(f"La columna objetivo '{target}' no existe en el CSV.")
            target_col = target

    # Separar X e y
    y_raw = df[target_col]
    X_df = df.drop(columns=[target_col])

    # Quitar filas con NaN en X o y
    data = pd.concat([X_df, y_raw], axis=1).dropna()
    X_df = data.drop(columns=[target_col])
    y_raw = data[target_col]

    # Variables categóricas en X -> one-hot
    X_df = pd.get_dummies(X_df, drop_first=False)

    # Codificar etiquetas a enteros y guardar nombres de clases
    lbl = LabelEncoder()
    y_int = lbl.fit_transform(y_raw.astype(str))
    class_names = [str(c) for c in lbl.classes_]

    X = X_df.values.astype(float)
    y = y_int.astype(int)
    feature_names = list(X_df.columns)
    return X, y, class_names, feature_names


def load_dataset(args):
    if args.csv:
        return load_from_csv(args.csv, args.target, args.sep)
    # Fallback: Iris
    iris = load_iris()
    X = iris.data
    y = iris.target
    class_names = list(iris.target_names)
    feature_names = list(iris.feature_names)
    return X, y, class_names, feature_names


def main():
    parser = argparse.ArgumentParser(description="ANN simple para clasificación multiclase")
    parser.add_argument("--csv", type=str, default=None, help="Ruta a un CSV para entrenar")
    parser.add_argument("--target", type=str, default=None, help="Nombre o índice de la columna objetivo")
    parser.add_argument("--sep", type=str, default=",", help="Separador del CSV (por defecto ,)")
    parser.add_argument("--test-size", type=float, default=0.25, help="Proporción para test (0-1)")
    parser.add_argument("--random-state", type=int, default=42, help="Semilla aleatoria")
    parser.add_argument("--epochs", type=int, default=200, help="Épocas de entrenamiento")
    parser.add_argument("--patience", type=int, default=15, help="Paciencia para EarlyStopping")
    parser.add_argument("--hidden", type=int, default=10, help="Neuronas en la capa oculta")
    parser.add_argument("--lr", type=float, default=0.05, help="Learning rate (SGD)")
    parser.add_argument("--no-show", action="store_true", help="No mostrar ventana de gráficos (útil en servidores)")
    parser.add_argument("--plot-out", type=str, default=None, help="Ruta para guardar la figura (PNG)")
    args = parser.parse_args()

    # 1) Cargar datos
    # Permitir que --target sea un índice numérico o nombre
    if args.target is not None:
        try:
            args.target = int(args.target)
        except ValueError:
            pass
    X, y_int, class_names, feature_names = load_dataset(args)

    # 2) Split: estratificado por etiquetas 1D
    X_train, X_test, y_train_int, y_test_int = train_test_split(
        X, y_int, test_size=args.test_size, random_state=args.random_state, stratify=y_int
    )

    # 3) Escalar (solo con train)
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # 4) One-hot de y
    try:
        encoder = OneHotEncoder(sparse_output=False)
    except TypeError:
        # compatibilidad con versiones viejas de sklearn
        encoder = OneHotEncoder(sparse=False)
    y_train = encoder.fit_transform(y_train_int.reshape(-1, 1))
    y_test = encoder.transform(y_test_int.reshape(-1, 1))

    n_features = X_train.shape[1]
    n_classes = y_train.shape[1]

    # 5) Modelo
    model = Sequential()
    model.add(Dense(args.hidden, input_dim=n_features, activation="relu"))  # capa oculta
    model.add(Dense(n_classes, activation="softmax"))                       # salida dinámica

    model.compile(optimizer=SGD(learning_rate=args.lr),
                  loss="categorical_crossentropy",
                  metrics=["accuracy"])

    # Early Stopping
    early_stop = EarlyStopping(monitor="val_loss", patience=args.patience, restore_best_weights=True)

    # 6) Entrenar
    history = model.fit(
        X_train, y_train,
        epochs=args.epochs,
        validation_split=0.2,
        callbacks=[early_stop],
        verbose=0
    )

    # 7) Guardar y cargar modelo
    if args.csv:
        base = os.path.splitext(os.path.basename(args.csv))[0]
        model_path = f"ann_{base}.h5"
    else:
        model_path = "iris_ann.h5"
    model.save(model_path)
    loaded_model = load_model(model_path)

    # 8) Predicción de ejemplo (toma el primer ejemplo de test)
    y_score_sample = loaded_model.predict(X_test[:1])
    pred_idx = int(np.argmax(y_score_sample[0]))
    pred_name = class_names[pred_idx] if 0 <= pred_idx < len(class_names) else str(pred_idx)
    print("Probabilidades (muestra de test):", y_score_sample[0])
    print("Clase predicha (muestra de test):", pred_name)

    # === Graficar ===
    plt.figure(figsize=(15, 4))

    # Curva de pérdida
    plt.subplot(1, 3, 1)
    plt.plot(history.history["loss"], label="Training Loss")
    plt.plot(history.history["val_loss"], label="Validation Loss")
    plt.xlabel("Épocas")
    plt.ylabel("Loss")
    plt.title("Curva de Pérdida (Training vs Validation)")
    plt.legend()

    # Curva de precisión
    plt.subplot(1, 3, 2)
    plt.plot(history.history["accuracy"], label="Training Acc")
    plt.plot(history.history["val_accuracy"], label="Validation Acc")
    plt.xlabel("Épocas")
    plt.ylabel("Accuracy")
    plt.title("Curva de Precisión (Training vs Validation)")
    plt.legend()

    # Curvas ROC (one-vs-rest)
    y_score = loaded_model.predict(X_test)
    fpr = {}
    tpr = {}
    roc_auc = {}
    for i in range(n_classes):
        fpr[i], tpr[i], _ = roc_curve(y_test[:, i], y_score[:, i])
        roc_auc[i] = auc(fpr[i], tpr[i])

    colors = cycle(["blue", "red", "green", "purple", "orange", "brown", "pink"]) 
    plt.subplot(1, 3, 3)
    for i, color in zip(range(n_classes), colors):
        cls_name = class_names[i] if i < len(class_names) else f"Clase {i}"
        plt.plot(fpr[i], tpr[i], color=color, lw=2, label=f"ROC {cls_name} (AUC = {roc_auc[i]:.2f})")
    plt.plot([0, 1], [0, 1], "k--")
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.title("Curvas ROC (One-vs-Rest)")
    plt.legend()

    plt.tight_layout()
    if args.plot_out:
        plt.savefig(args.plot_out, dpi=150, bbox_inches="tight")
        print(f"Figura guardada en: {args.plot_out}")
    if not args.no_show:
        plt.show()


if __name__ == "__main__":
    main()
