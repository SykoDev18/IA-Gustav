import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import precision_score, roc_curve, auc, accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import os

class PerceptronSigmoide:
    def __init__(self, input_size, lr=0.1, epochs=1000):
        self.weights = np.random.randn(input_size + 1) * 0.01  # incluye bias
        self.lr = lr
        self.epochs = epochs

    def sigmoid(self, x):
        return 1 / (1 + np.exp(-x))

    def sigmoid_derivative(self, x):
        return x * (1 - x)

    def predict(self, x):
        x = np.insert(x, 0, 1)  # añadir bias
        summation = np.dot(self.weights, x)
        return self.sigmoid(summation)

    def predict_class(self, x):
        prob = self.predict(x)
        return int(prob >= 0.5)

    def fit(self, X, y, X_val=None, y_val=None):
        loss_history = []
        precision_history = []
        accuracy_history = []
        val_loss_history = []
        for i in range(self.epochs):
            epoch_loss = 0
            predictions = []
            for xi, target in zip(X, y):
                xi = np.insert(xi, 0, 1)  # añadir bias
                summation = np.dot(self.weights, xi)
                output = self.sigmoid(summation)
                error = target - output
                # Gradiente descendente
                self.weights += self.lr * error * self.sigmoid_derivative(output) * xi
                epoch_loss += error ** 2
                predictions.append(int(output >= 0.5))
            epoch_loss /= len(X)
            loss_history.append(epoch_loss)
            precision = precision_score(y, predictions, zero_division=0)
            precision_history.append(precision)
            accuracy = accuracy_score(y, predictions)
            accuracy_history.append(accuracy)
            
            # Calcular pérdida en validación si se proporciona
            if X_val is not None and y_val is not None:
                val_loss = np.mean([(self.predict(xi) - target)**2 for xi, target in zip(X_val, y_val)])
                val_loss_history.append(val_loss)
            
            if i % 100 == 0:
                print(f"Epoca No. {i}, Loss: {epoch_loss:.4f}, Precision: {precision:.4f}, Accuracy: {accuracy:.4f}")
        print(f"Epoca No. {self.epochs-1}")
        return loss_history, precision_history, accuracy_history, val_loss_history

def load_csv_data(filepath, target_column=-1):
    """Carga datos desde un CSV, codifica variables categóricas y prepara target binario."""
    df = pd.read_csv(filepath)

    # Determinar columna objetivo
    if isinstance(target_column, int):
        target_col_name = df.columns[target_column]
    else:
        target_col_name = target_column if target_column in df.columns else df.columns[-1]

    y_raw = df[target_col_name]
    X_df = df.drop(columns=[target_col_name])

    # Preparar y (binario). Si hay >2 clases, tomar las primeras dos.
    if y_raw.dtype == "object" or str(y_raw.dtype).startswith("category"):
        unique_labels = pd.unique(y_raw.dropna())
        if len(unique_labels) <= 1:
            raise ValueError("El target debe tener al menos 2 clases.")
        if len(unique_labels) > 2:
            print(f"Target tiene {len(unique_labels)} clases. Usando solo las primeras dos para binario.")
            mask = y_raw.isin([unique_labels[0], unique_labels[1]])
            y_raw = y_raw[mask]
            X_df = X_df[mask]
            unique_labels = unique_labels[:2]
        y = pd.Categorical(y_raw, categories=unique_labels).codes
    else:
        # y numérico: si hay más de 2 valores distintos, usar las dos primeras clases
        unique_vals = pd.unique(y_raw.dropna())
        if len(unique_vals) <= 1:
            raise ValueError("El target debe tener al menos 2 clases.")
        if len(unique_vals) > 2:
            print(f"Target numérico con {len(unique_vals)} clases. Usando solo las primeras dos para binario.")
            vals = list(sorted(unique_vals))
            mask = y_raw.isin(vals[:2])
            y_raw = y_raw[mask]
            X_df = X_df[mask]
            y = pd.Categorical(y_raw, categories=vals[:2]).codes
        else:
            y = y_raw.values

    # Codificar X: one-hot para categóricas y cast a float
    X_encoded = pd.get_dummies(X_df, drop_first=True)
    # Convertir a numérico forzando errores a NaN y luego rellenar
    X_encoded = X_encoded.apply(pd.to_numeric, errors='coerce')
    X_encoded = X_encoded.fillna(0.0)

    X = X_encoded.values.astype(float)
    columns = [*X_encoded.columns.tolist(), target_col_name]

    return X, y, columns

def check_linear_separability(X, y, epochs=10000, lr=0.1):
    """Verifica si los datos son linealmente separables entrenando un perceptrón."""
    p = PerceptronSigmoide(input_size=X.shape[1], lr=lr, epochs=epochs)
    loss_hist, prec_hist, acc_hist, _ = p.fit(X, y)
    predictions = [p.predict_class(xi) for xi in X]
    accuracy = accuracy_score(y, predictions)
    return accuracy == 1.0, accuracy

def plot_curves(loss_history, precision_history, accuracy_history, X_train, y_train, X_val, y_val, model, val_loss_history, title_prefix=""):
    """Grafica las curvas de pérdida, precisión y ROC."""
    epochs = range(len(loss_history))
    
    # Curva de pérdida
    plt.figure(figsize=(12, 4))
    plt.subplot(1, 3, 1)
    plt.plot(epochs, loss_history, label='Pérdida Entrenamiento')
    plt.plot(epochs, val_loss_history, label='Pérdida Validación', linestyle='--')
    plt.xlabel('Épocas')
    plt.ylabel('Pérdida')
    plt.title((title_prefix + ' - ' if title_prefix else '') + 'Curva de Pérdida')
    plt.legend()
    
    # Curva de precisión
    plt.subplot(1, 3, 2)
    plt.plot(epochs, precision_history, label='Precisión Entrenamiento', color='orange')
    plt.plot(epochs, accuracy_history, label='Exactitud Entrenamiento', color='green')
    # Calcular precisión y exactitud en val
    val_prec_hist = [precision_score(y_val, [model.predict_class(xi) for xi in X_val], zero_division=0)] * len(epochs)
    val_acc_hist = [accuracy_score(y_val, [model.predict_class(xi) for xi in X_val])] * len(epochs)
    plt.plot(epochs, val_prec_hist, label='Precisión Validación', color='red', linestyle='--')
    plt.plot(epochs, val_acc_hist, label='Exactitud Validación', color='blue', linestyle='--')
    plt.xlabel('Épocas')
    plt.ylabel('Métrica')
    plt.title((title_prefix + ' - ' if title_prefix else '') + 'Precisión y Exactitud')
    plt.legend()
    
    # Curva ROC
    plt.subplot(1, 3, 3)
    # ROC para entrenamiento
    train_probs = [model.predict(xi) for xi in X_train]
    # Evitar errores si falta alguna clase
    try:
        fpr_train, tpr_train, _ = roc_curve(y_train, train_probs)
    except ValueError:
        fpr_train, tpr_train = [0,1], [0,1]
    roc_auc_train = auc(fpr_train, tpr_train)
    plt.plot(fpr_train, tpr_train, label=f'ROC Entrenamiento (AUC = {roc_auc_train:.2f})')
    
    # ROC para validación
    val_probs = [model.predict(xi) for xi in X_val]
    try:
        fpr_val, tpr_val, _ = roc_curve(y_val, val_probs)
    except ValueError:
        fpr_val, tpr_val = [0,1], [0,1]
    roc_auc_val = auc(fpr_val, tpr_val)
    plt.plot(fpr_val, tpr_val, label=f'ROC Validación (AUC = {roc_auc_val:.2f})', linestyle='--')
    
    plt.plot([0, 1], [0, 1], 'k--')
    plt.xlabel('Tasa de Falsos Positivos')
    plt.ylabel('Tasa de Verdaderos Positivos')
    plt.title((title_prefix + ' - ' if title_prefix else '') + 'Curva ROC')
    plt.legend()
    
    plt.tight_layout()
    # Mostrar y devolver la figura para opcionalmente guardarla
    plt.show()

def analyze_data(X, y, data_type="datos"):
    """Analiza los datos: separabilidad y entrena el modelo."""
    print(f"\n--- Análisis de {data_type} ---")
    
    # Dividir en train/validation
    X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.3, random_state=42)
    
    # Verificar separabilidad lineal
    separable, acc = check_linear_separability(X_train, y_train)
    print(f"¿Linealmente separable? {separable} (Exactitud final: {acc:.4f})")
    
    # Entrenar modelo
    p = PerceptronSigmoide(input_size=X_train.shape[1], lr=0.1, epochs=1000)
    loss_hist, prec_hist, acc_hist, val_loss_hist = p.fit(X_train, y_train, X_val, y_val)
    
    # Calcular métricas en validation
    val_predictions = [p.predict_class(xi) for xi in X_val]
    val_probs = [p.predict(xi) for xi in X_val]
    val_precision = precision_score(y_val, val_predictions, zero_division=0)
    val_accuracy = accuracy_score(y_val, val_predictions)
    
    print(f"Desempeño en validación - Precisión: {val_precision:.4f}, Exactitud: {val_accuracy:.4f}")
    
    # Graficar
    plot_curves(loss_hist, prec_hist, acc_hist, X_train, y_train, X_val, y_val, p, val_loss_hist, title_prefix=str(data_type))
    
    return p

def analyze_csv(filepath):
    """Analiza un archivo CSV."""
    if not os.path.exists(filepath):
        print(f"Archivo {filepath} no encontrado.")
        return
    
    X, y, columns = load_csv_data(filepath)
    print(f"Datos cargados: {X.shape[0]} muestras, {X.shape[1]} características")
    print(f"Columnas: {columns}")
    
    # Normalizar datos
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    base = os.path.basename(filepath)
    analyze_data(X_scaled, y, f"CSV: {base}")

def analyze_all_csvs_in_data():
    data_dir = os.path.join(os.path.dirname(__file__), 'Data')
    if not os.path.isdir(data_dir):
        print(f"Directorio Data no encontrado: {data_dir}")
        return
    csvs = [f for f in os.listdir(data_dir) if f.lower().endswith('.csv')]
    if not csvs:
        print("No se encontraron CSVs en Data/")
        return
    for csv_name in csvs:
        path = os.path.join(data_dir, csv_name)
        try:
            analyze_csv(path)
        except Exception as e:
            print(f"Error analizando {csv_name}: {e}")

def analyze_logical_gate(gate_name, X, y):
    """Analiza una compuerta lógica."""
    print(f"\nAnálisis de compuerta lógica: {gate_name}")
    analyze_data(X, y, gate_name)

# -----------------------------
# Ejemplos de análisis
# -----------------------------

# Compuerta lógica AND
X_and = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])
y_and = np.array([0, 0, 0, 1])

analyze_logical_gate("AND", X_and, y_and)

# Compuerta lógica OR
X_or = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])
y_or = np.array([0, 1, 1, 1])

# Compuerta lógica XOR (no linealmente separable)
X_xor = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])
y_xor = np.array([0, 1, 1, 0])

analyze_logical_gate("XOR", X_xor, y_xor)

# Analizar todos los CSV en Data/
analyze_all_csvs_in_data()
