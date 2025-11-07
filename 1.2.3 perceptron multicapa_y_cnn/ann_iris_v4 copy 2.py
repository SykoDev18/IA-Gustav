'''
    Ejemplo generalizado: carga cualquier CSV de la carpeta Data, permite elegir la
    columna objetivo y entrena un perceptrón multicapa simple con Early Stopping.

    • Maneja clasificación binaria y multiclase automáticamente.
    • Procesa variables categóricas en X con one-hot (pandas.get_dummies).
    • Estandariza las características con StandardScaler.
    • Traza pérdidas, accuracy y curvas ROC.
'''
from pathlib import Path
import os
import sys
from typing import Optional, List
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler, LabelEncoder
from sklearn.metrics import roc_curve, auc
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import Dense
from tensorflow.keras.optimizers import SGD
from tensorflow.keras.callbacks import EarlyStopping
from itertools import cycle


def listar_csvs_en_data() -> List[Path]:
    """Lista archivos .csv dentro de la carpeta Data (al nivel del repositorio)."""
    script_dir = Path(__file__).resolve().parent
    data_dir = script_dir.parent / "Data"
    if not data_dir.exists():
        print(f"No se encontró la carpeta Data en: {data_dir}")
        return []
    return sorted([p for p in data_dir.glob("*.csv") if p.is_file()])


def elegir_opcion(opciones: List[str], prompt: str) -> int:
    """Pide al usuario elegir una opción por índice."""
    while True:
        try:
            sel = input(prompt).strip()
            idx = int(sel)
            if 0 <= idx < len(opciones):
                return idx
        except Exception:
            pass
        print("Entrada inválida. Intenta de nuevo.")


def _make_onehot_encoder():
    try:
        return OneHotEncoder(sparse_output=False)
    except TypeError:
        # Compatibilidad con scikit-learn < 1.2
        return OneHotEncoder(sparse=False)


def cargar_csv(csv_path: Path, target_col: Optional[str] = None):
    """
    Carga un CSV y devuelve (X, y, scaler, y_onehot, class_names, is_binary).
    - Si target_col es None, usa la última columna del CSV.
    - Convierte X a numérico con get_dummies.
    - y se etiqueta con LabelEncoder; para multiclase se devuelve one-hot.
    """
    df = pd.read_csv(csv_path)
    df = df.dropna(axis=0).reset_index(drop=True)

    if df.empty or df.shape[1] < 2:
        raise ValueError("El CSV debe tener al menos 2 columnas y filas válidas.")

    if target_col is None:
        target_col = df.columns[-1]

    if target_col not in df.columns:
        raise ValueError(f"La columna objetivo '{target_col}' no existe en el CSV.")

    y_raw = df[target_col]
    X_raw = df.drop(columns=[target_col])

    # One-hot para características categóricas
    X_proc = pd.get_dummies(X_raw, drop_first=False)

    # Escalado
    scaler = StandardScaler()
    X = scaler.fit_transform(X_proc.values)

    # Etiquetas
    lbl = LabelEncoder()
    y_int = lbl.fit_transform(y_raw.astype(str))
    class_names = list(lbl.classes_)

    n_classes = len(class_names)
    is_binary = n_classes == 2

    if is_binary:
        # Para binario usamos una neurona (sigmoid); y como 0/1, forma (n,1)
        y = y_int.astype(np.float32).reshape(-1, 1)
        y_oh = None
    else:
        # Multiclase -> one-hot
        y_int_col = y_int.reshape(-1, 1)
        enc = _make_onehot_encoder()
        y_oh = enc.fit_transform(y_int_col)
        y = y_oh

    feature_names = list(X_proc.columns)
    return X, y, scaler, y_oh, class_names, is_binary, feature_names


def construir_modelo(input_dim: int, n_classes: int):
    """Crea un MLP simple adaptado a binario/multiclase."""
    hidden_units = max(8, min(64, input_dim * 2))
    model = Sequential()
    model.add(Dense(hidden_units, input_dim=input_dim, activation="relu"))
    if n_classes == 2:
        model.add(Dense(1, activation="sigmoid"))
        loss = "binary_crossentropy"
    else:
        model.add(Dense(n_classes, activation="softmax"))
        loss = "categorical_crossentropy"

    model.compile(optimizer=SGD(learning_rate=0.05), loss=loss, metrics=["accuracy"])
    return model


def main():
    csvs = listar_csvs_en_data()
    if not csvs:
        print("No hay CSVs en la carpeta Data. Coloca tus archivos ahí y vuelve a intentar.")
        sys.exit(1)

    print("CSV disponibles en Data:")
    for i, p in enumerate(csvs):
        print(f"  [{i}] {p.name}")

    idx = elegir_opcion([p.name for p in csvs], "Elige el CSV por índice: ")
    csv_path = csvs[idx]

    # Elegir columna objetivo (por defecto la última)
    df_preview = pd.read_csv(csv_path, nrows=1)
    cols = list(df_preview.columns)
    print("Columnas del CSV:")
    for j, c in enumerate(cols):
        print(f"  [{j}] {c}")
    print("Por defecto se usará la última columna como objetivo.")

    try:
        target_idx_str = input("Elige índice de la columna objetivo (Enter para última): ").strip()
        target_col = cols[int(target_idx_str)] if target_idx_str else cols[-1]
    except Exception:
        target_col = cols[-1]

    print(f"Usando columna objetivo: {target_col}")

    X, y, scaler, y_oh, class_names, is_binary, feature_names = cargar_csv(csv_path, target_col)

    # División estratificada cuando es clasificación (si multiclase, estratificar por la clase entera)
    if is_binary:
        stratify_y = y
    else:
        # Para estratificar, necesitamos una etiqueta 1D; usamos la clase argmax
        stratify_y = np.argmax(y, axis=1)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=stratify_y
    )

    model = construir_modelo(input_dim=X.shape[1], n_classes=(2 if is_binary else len(class_names)))
    early_stop = EarlyStopping(monitor="val_loss", patience=15, restore_best_weights=True)

    # Entrenamiento
    history = model.fit(
        X_train, y_train,
        epochs=200,
        validation_split=0.2,
        callbacks=[early_stop],
        verbose=0
    )

    # Guardar y recargar modelo en carpeta 'models' a nivel del proyecto
    script_dir = Path(__file__).resolve().parent
    models_dir = script_dir.parent / "models"
    models_dir.mkdir(parents=True, exist_ok=True)
    model_path = models_dir / f"ann_{csv_path.stem}.h5"
    model.save(model_path.as_posix())
    print(f"Modelo guardado en: {model_path}")
    loaded_model = load_model(model_path.as_posix())

    # Probar con la primera fila de prueba
    sample = X_test[:1]
    pred = loaded_model.predict(sample, verbose=0)
    if is_binary:
        prob = float(pred.ravel()[0])
        pred_class = class_names[int(prob >= 0.5)]
        true_class = class_names[int(y_test[:1].ravel()[0])]
        print(f"Probabilidad de clase '{class_names[1]}' = {prob:.4f}")
        print(f"Predicción: {pred_class} | Real: {true_class}")
    else:
        pred_idx = int(np.argmax(pred, axis=1)[0])
        true_idx = int(np.argmax(y_test[:1], axis=1)[0])
        print("Probabilidades:", pred[0])
        print(f"Clase predicha: {class_names[pred_idx]} | Real: {class_names[true_idx]}")

    # === Gráficas ===
    plt.figure(figsize=(16, 4))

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

    # Curva ROC
    plt.subplot(1, 3, 3)
    y_score = loaded_model.predict(X_test, verbose=0)

    if is_binary:
        # y_test es 0/1, y_score es probabilidad de clase positiva (tomamos índice 1)
        y_true = y_test.astype(int).ravel()
        y_prob = y_score.ravel()
        fpr, tpr, _ = roc_curve(y_true, y_prob)
        roc_auc = auc(fpr, tpr)
        plt.plot(fpr, tpr, color="blue", lw=2, label=f"ROC (AUC = {roc_auc:.2f})")
        plt.plot([0, 1], [0, 1], "k--")
        plt.title("Curva ROC (binaria)")
    else:
        n_classes = len(class_names)
        fpr = {}
        tpr = {}
        roc_auc = {}
        for i in range(n_classes):
            fpr[i], tpr[i], _ = roc_curve(y_test[:, i], y_score[:, i])
            roc_auc[i] = auc(fpr[i], tpr[i])
        colors = cycle(["C0", "C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9"])
        for i, color in zip(range(n_classes), colors):
            plt.plot(fpr[i], tpr[i], color=color, lw=2,
                     label=f"ROC {class_names[i]} (AUC = {roc_auc[i]:.2f})")
        plt.plot([0, 1], [0, 1], "k--")
        plt.title("Curvas ROC (One-vs-Rest)")

    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.legend()

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
