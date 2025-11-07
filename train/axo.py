"""
Sistema Experto - Flask (single-file)

Requisitos (instalar):
pip install flask pandas scikit-learn matplotlib joblib numpy

Uso:
python Sistema_Experto_app.py
Abrir: http://127.0.0.1:5000

Descripción:
- Interfaz para subir CSV y previsualizarlo
- Seleccionar variable objetivo (label)
- Elegir algoritmo: ID3 (DecisionTree - entropy) o K-NN
- Validación: K-Fold o Hold-Out
- Entrenar y ver métricas (accuracy, classification report), plot de matriz de confusión
- Interfaz para clasificar nuevos ejemplos (un solo ejemplo por formulario o CSV por lote)

Notas: aplicación de demostración. No está pensada para producción (persistencia mínima en memoria/archivo).
"""
from flask import Flask, request, redirect, url_for, render_template_string, send_file, flash, make_response
import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt
from io import BytesIO
import joblib
import os

app = Flask(__name__)
app.secret_key = 'cambiar_esta_clave_en_prod'

# Global storage (simple demo)
STATE = {
    'df': None,
    'X_cols': None,
    'label_col': None,
    'model': None,
    'last_metrics': None,
    'last_confusion': None
}

INDEX_HTML = """
<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Sistema Experto</title>
  <style>
    :root{--bg:#f6f7fb;--card:#ffffff;--muted:#6b6f76}
    html,body{height:100%;margin:0;font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial;background:linear-gradient(180deg,#f3f4f8, #eef2fb);}
    .container{max-width:1100px;margin:28px auto;padding:20px}
    .nav{display:flex;gap:12px;align-items:center;margin-bottom:18px}
    .brand{font-weight:700;font-size:20px}
    .nav a{padding:8px 12px;border-radius:10px;text-decoration:none;color:var(--muted)}
    .nav a.active, .nav a:hover{background:rgba(20,20,30,0.06);color:#111}
    .card{background:var(--card);border-radius:14px;padding:18px;box-shadow:0 6px 18px rgba(20,20,50,0.06);}
    .grid{display:grid;grid-template-columns:1fr 340px;gap:18px}
    label{display:block;margin-top:8px;color:#333;font-size:14px}
    input[type=file],select,input[type=number],input[type=text]{width:100%;padding:8px;border-radius:8px;border:1px solid #e6e8ef}
    button{background:#0b76ff;color:#fff;border:none;padding:10px 14px;border-radius:10px;cursor:pointer}
    table{width:100%;border-collapse:collapse}
    th,td{padding:8px;border-bottom:1px solid #f0f2f6;font-size:13px}
    .muted{color:var(--muted);font-size:13px}
    .small{font-size:12px;color:#666}
  </style>
</head>
<body>
  <div class="container">
    <div class="nav">
      <div class="brand">🍎 Sistema Experto</div>
      <a href="/" class="active">Entrenar</a>
      <a href="/dataset">Base de Datos</a>
      <a href="/classify">Clasificar</a>
      <a href="/about">Acerca</a>
    </div>

    <div class="grid">
      <div>
        <div class="card">
          <h3>1) Subir dataset (CSV)</h3>
          <form method="post" action="/upload" enctype="multipart/form-data">
            <label>Archivo CSV</label>
            <input type="file" name="csvfile" accept=".csv" required>
            <label>¿El CSV tiene encabezado?</label>
            <select name="header"><option value="true" selected>Sí</option><option value="false">No</option></select>
            <div style="margin-top:10px;display:flex;gap:8px">
              <button type="submit">Subir y previsualizar</button>
              <a href="/dataset" style="align-self:center;margin-left:6px" class="small">Ver dataset</a>
            </div>
          </form>
        </div>

        <div class="card" style="margin-top:14px">
          <h3>2) Configurar entrenamiento</h3>
          <form method="post" action="/train">
            <label>Variable objetivo (label)</label>
            <select name="label_col" required>
              {% if cols %}
                <option value="">-- seleccione la columna objetivo --</option>
                {% for c in cols %}
                  <option value="{{c}}">{{c}}</option>
                {% endfor %}
              {% else %}
                <option value="">Suba primero un CSV</option>
              {% endif %}
            </select>

            <label>Algoritmo</label>
            <select name="algorithm">
              <option value="id3">ID3 (árbol - entropía)</option>
              <option value="knn">K-Nearest Neighbors</option>
            </select>

            <label>Validación</label>
            <select name="validation" onchange="document.getElementById('kfoldrow').style.display = this.value=='kfold' ? 'block':'none'">
              <option value="holdout">Hold-out</option>
              <option value="kfold">K-Fold cross-validation</option>
            </select>

            <div id="kfoldrow" style="display:none">
              <label>K (para K-Fold o para K en KNN)</label>
              <input type="number" name="k" min="2" max="50" value="5">
            </div>

            <label>Tamaño test (si Hold-out)</label>
            <input type="number" name="test_size" min="1" max="99" value="20">%

            <div style="margin-top:10px">
              <button type="submit">Entrenar</button>
            </div>
          </form>
        </div>

        <div class="card" style="margin-top:14px">
          <h3>Métricas</h3>
          {% if metrics %}
            <div class="small">Accuracy (promedio / holdout): <strong>{{metrics['accuracy']}}</strong></div>
            <pre class="small">{{report}}</pre>
            <div style="margin-top:6px"><img src="/plot/confusion.png" alt="confusion" style="width:100%;border-radius:8px"></div>
            <div style="margin-top:8px">
              <a href="/download_model">Descargar modelo (.joblib)</a>
            </div>
          {% else %}
            <div class="muted">No hay métricas todavía. Entrene un modelo para ver resultados.</div>
          {% endif %}
        </div>
      </div>

      <div>
        <div class="card">
          <h3>Vista rápida del dataset</h3>
          {% if head_html %}
            <div style="max-height:360px;overflow:auto">{{ head_html|safe }}</div>
            <div style="margin-top:8px" class="small">Filas: {{n_rows}} — Columnas: {{n_cols}}</div>
          {% else %}
            <div class="muted">Aún no hay dataset. Sube un CSV a la izquierda.</div>
          {% endif %}
        </div>

        <div class="card" style="margin-top:14px">
          <h3>Acciones</h3>
          <form method="post" action="/clear" style="display:inline">
            <button type="submit">Limpiar estado</button>
          </form>
          <div style="margin-top:8px" class="small muted">Sugerencia: para mejores resultados, convierte variables categóricas a valores razonables y evita columnas con demasiados nulos.</div>
        </div>

      </div>
    </div>

  </div>
</body>
</html>
"""

DATASET_HTML = """
<!doctype html>
<html lang="es"><head><meta charset="utf-8"><title>Dataset</title><style>body{font-family:-apple-system,BlinkMacSystemFont,Segoe UI,Roboto,Helvetica,Arial;background:#f3f4f8;margin:0;padding:20px}.card{background:#fff;padding:18px;border-radius:12px;max-width:1100px;margin:0 auto;box-shadow:0 6px 20px rgba(20,20,50,0.06)}table{width:100%;border-collapse:collapse}th,td{padding:8px;border-bottom:1px solid #f0f2f6}</style></head><body>
<div class="card">
  <a href="/">⟵ Volver</a>
  <h2>Dataset — vista completa</h2>
  {% if df_html %}
    <div style="overflow:auto;max-height:600px">{{ df_html|safe }}</div>
  {% else %}
    <div>No hay dataset</div>
  {% endif %}
</div>
</body></html>
"""

CLASSIFY_HTML = """
<!doctype html>
<html lang="es"><head><meta charset="utf-8"><title>Clasificar</title><style>body{font-family:-apple-system,BlinkMacSystemFont,Segoe UI,Roboto,Helvetica,Arial;background:#f3f4f8;margin:0;padding:20px}.card{background:#fff;padding:18px;border-radius:12px;max-width:900px;margin:0 auto;box-shadow:0 6px 20px rgba(20,20,50,0.06)}label{display:block;margin-top:8px}input,select{padding:8px;border-radius:8px;border:1px solid #e6e8ef;width:100%}button{background:#0b76ff;color:#fff;border:none;padding:10px 14px;border-radius:10px;cursor:pointer}</style></head><body>
<div class="card">
  <a href="/">⟵ Volver</a>
  <h2>Clasificar nuevos ejemplos</h2>
  {% if not model %}
    <div>No hay modelo entrenado. Entrene uno primero.</div>
  {% else %}
    <h3>Clasificar un sólo ejemplo</h3>
    <form method="post" action="/predict">
      {% for c in X_cols %}
        <label>{{c}}</label>
        <input type="text" name="f_{{loop.index0}}" required>
      {% endfor %}
      <div style="margin-top:10px"><button type="submit">Predecir</button></div>
    </form>

    <hr>
    <h3>O subir un CSV con las mismas columnas</h3>
    <form method="post" action="/predict_csv" enctype="multipart/form-data">
      <label>CSV (sin columna label)</label>
      <input type="file" name="csvfile" accept=".csv" required>
      <div style="margin-top:8px"><button type="submit">Clasificar archivo</button></div>
    </form>
  {% endif %}

  {% if prediction is defined %}
    <h3>Resultado</h3>
    <div>Predicción: <strong>{{prediction}}</strong></div>
  {% endif %}

  {% if batch_html %}
    <h3>Predicciones (archivo)</h3>
    <div style="overflow:auto;max-height:360px">{{batch_html|safe}}</div>
    <a href="/download_predictions">Descargar CSV con predicciones</a>
  {% endif %}

</div></body></html>
"""

ABOUT_HTML = """
<!doctype html>
<html lang="es"><head><meta charset="utf-8"><title>Acerca</title><style>body{font-family:-apple-system,BlinkMacSystemFont,Segoe UI,Roboto,Helvetica,Arial;background:#f3f4f8;margin:0;padding:20px}.card{background:#fff;padding:18px;border-radius:12px;max-width:900px;margin:0 auto;box-shadow:0 6px 20px rgba(20,20,50,0.06)}</style></head><body><div class="card"><a href="/">⟵ Volver</a><h2>Acerca de Sistema Experto</h2><p>Pequeña demo para entrenar modelos desde CSV y clasificar ejemplos nuevos. Algoritmos: ID3 (DecisionTree entropía) y K-NN.</p></div></body></html>
"""


@app.route('/')
def index():
    df = STATE['df']
    cols = list(df.columns) if df is not None else None
    head_html = None
    n_rows = n_cols = 0
    if df is not None:
        head_html = df.head(8).to_html(classes='table', index=False)
        n_rows, n_cols = df.shape
    metrics = STATE['last_metrics']
    report = STATE.get('last_report')
    return render_template_string(INDEX_HTML, cols=cols, head_html=head_html, n_rows=n_rows, n_cols=n_cols, metrics=metrics, report=report)


@app.route('/upload', methods=['POST'])
def upload():
    if 'csvfile' not in request.files:
        flash('No file')
        return redirect(url_for('index'))
    file = request.files['csvfile']
    header = request.form.get('header','true') == 'true'
    try:
        if header:
            df = pd.read_csv(file)
        else:
            df = pd.read_csv(file, header=None)
            # generate column names
            df.columns = [f'col_{i}' for i in range(df.shape[1])]
        STATE['df'] = df
        STATE['model'] = None
        STATE['last_metrics'] = None
        STATE['last_confusion'] = None
        STATE['last_report'] = None
        flash('Dataset cargado correctamente')
    except Exception as e:
        flash(f'Error al leer CSV: {e}')
    return redirect(url_for('index'))


@app.route('/train', methods=['POST'])
def train():
    df = STATE['df']
    if df is None:
        flash('Suba primero un dataset')
        return redirect(url_for('index'))
    label_col = request.form.get('label_col')
    algorithm = request.form.get('algorithm','id3')
    validation = request.form.get('validation','holdout')
    k = int(request.form.get('k') or 5)
    test_size_pct = int(request.form.get('test_size') or 20)
    if label_col not in df.columns:
        flash('Columna label inválida')
        return redirect(url_for('index'))

    STATE['label_col'] = label_col

    # Prepare X, y: simple preprocessing (dummies for categoricals)
    X = df.drop(columns=[label_col]).copy()
    y = df[label_col].copy()

    # Fill nulos
    X = X.fillna('')
    # Convert categorical using get_dummies (simple)
    X_proc = pd.get_dummies(X.astype(str), drop_first=True)

    STATE['X_cols'] = list(X_proc.columns)

    if algorithm == 'id3':
        model = DecisionTreeClassifier(criterion='entropy')
    else:
        # KNN: use k from form
        model = KNeighborsClassifier(n_neighbors=max(1,k))

    metrics = {}
    report_text = ''
    if validation == 'kfold':
        try:
            scores = cross_val_score(model, X_proc, y, cv=k, scoring='accuracy')
            metrics['accuracy'] = f"{scores.mean():.4f} ± {scores.std():.4f}"
            # train on full data for later predictions
            model.fit(X_proc, y)
            STATE['model'] = model
            STATE['last_metrics'] = metrics
            STATE['last_report'] = 'Cross-val scores: ' + ','.join([f'{s:.3f}' for s in scores])
            STATE['last_confusion'] = None
            flash('Entrenamiento completo (k-fold)')
        except Exception as e:
            flash(f'Error en k-fold: {e}')
    else:
        # holdout
        test_size = max(1, min(99, test_size_pct))/100.0
        X_train, X_test, y_train, y_test = train_test_split(X_proc, y, test_size=test_size, random_state=42)
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        metrics['accuracy'] = f"{acc:.4f}"
        report_text = classification_report(y_test, y_pred)
        cm = confusion_matrix(y_test, y_pred)
        STATE['model'] = model
        STATE['last_metrics'] = metrics
        STATE['last_report'] = report_text
        STATE['last_confusion'] = cm
        # save model
        joblib.dump({'model': model, 'X_cols': STATE['X_cols']}, 'model.joblib')
        flash('Entrenamiento completo (hold-out)')

    return redirect(url_for('index'))


@app.route('/plot/confusion.png')
def plot_confusion():
    cm = STATE.get('last_confusion')
    if cm is None:
        # empty placeholder
        fig = plt.figure(figsize=(4,3))
        plt.text(0.5,0.5,'No hay matriz',ha='center',va='center')
    else:
        fig = plt.figure(figsize=(4,3))
        plt.imshow(cm)
        plt.title('Matriz de confusión')
        plt.xlabel('Predicho')
        plt.ylabel('Verdadero')
        for (i, j), val in np.ndenumerate(cm):
            plt.text(j, i, f"{val}", ha='center', va='center')
        plt.tight_layout()
    buf = BytesIO()
    fig.savefig(buf, format='png', bbox_inches='tight')
    plt.close(fig)
    buf.seek(0)
    return send_file(buf, mimetype='image/png')


@app.route('/dataset')
def dataset_view():
    df = STATE['df']
    if df is None:
        return render_template_string(DATASET_HTML, df_html=None)
    else:
        df_html = df.to_html(index=False)
        return render_template_string(DATASET_HTML, df_html=df_html)


@app.route('/clear', methods=['POST'])
def clear_state():
    STATE['df'] = None
    STATE['model'] = None
    STATE['X_cols'] = None
    STATE['label_col'] = None
    STATE['last_metrics'] = None
    STATE['last_confusion'] = None
    STATE['last_report'] = None
    try:
        os.remove('model.joblib')
    except:
        pass
    flash('Estado limpiado')
    return redirect(url_for('index'))


@app.route('/download_model')
def download_model():
    if os.path.exists('model.joblib'):
        return send_file('model.joblib', as_attachment=True, download_name='sistema_experto_model.joblib')
    else:
        flash('No hay modelo guardado')
        return redirect(url_for('index'))


@app.route('/classify')
def classify():
    model = STATE.get('model')
    X_cols = STATE.get('X_cols')
    return render_template_string(CLASSIFY_HTML, model=model, X_cols=X_cols)


@app.route('/predict', methods=['POST'])
def predict_one():
    model = STATE.get('model')
    if model is None:
        flash('No hay modelo')
        return redirect(url_for('classify'))
    X_cols = STATE.get('X_cols')
    # collect inputs in order
    vals = []
    for i in range(len(X_cols)):
        v = request.form.get(f'f_{i}', '')
        vals.append(v)
    # Build DataFrame and apply same preprocessing
    df_new = pd.DataFrame([vals], columns=X_cols)
    # The model was trained on get_dummies of original columns: we must align.
    # Simpler approach: read original df, re-create preprocessing from it
    original_df = STATE['df']
    label = STATE['label_col']
    X_orig = original_df.drop(columns=[label]).copy()
    # create dummies using columns from STATE['X_cols']
    X_new_proc = pd.get_dummies(df_new.astype(str))
    # align columns
    for c in STATE['X_cols']:
        if c not in X_new_proc.columns:
            X_new_proc[c] = 0
    X_new_proc = X_new_proc[STATE['X_cols']]
    y_pred = model.predict(X_new_proc)
    return render_template_string(CLASSIFY_HTML, model=model, X_cols=STATE['X_cols'], prediction=y_pred[0])


# Store predictions for download
LAST_PRED_FILE = 'predictions_out.csv'

@app.route('/predict_csv', methods=['POST'])
def predict_csv():
    model = STATE.get('model')
    if model is None:
        flash('No hay modelo entrenado')
        return redirect(url_for('classify'))
    if 'csvfile' not in request.files:
        flash('No file')
        return redirect(url_for('classify'))
    file = request.files['csvfile']
    try:
        df_new = pd.read_csv(file)
    except Exception as e:
        flash(f'Error leyendo CSV: {e}')
        return redirect(url_for('classify'))
    # Preprocess similarly
    X_new_proc = pd.get_dummies(df_new.astype(str))
    for c in STATE['X_cols']:
        if c not in X_new_proc.columns:
            X_new_proc[c] = 0
    X_new_proc = X_new_proc[STATE['X_cols']]
    preds = model.predict(X_new_proc)
    out = df_new.copy()
    out['prediction'] = preds
    out.to_csv(LAST_PRED_FILE, index=False)
    batch_html = out.head(20).to_html(index=False)
    return render_template_string(CLASSIFY_HTML, model=model, X_cols=STATE['X_cols'], batch_html=batch_html)


@app.route('/download_predictions')
def download_predictions():
    if os.path.exists(LAST_PRED_FILE):
        return send_file(LAST_PRED_FILE, as_attachment=True)
    else:
        flash('No hay predicciones guardadas')
        return redirect(url_for('classify'))


@app.route('/about')
def about():
    return render_template_string(ABOUT_HTML)


if __name__ == '__main__':
    app.run(debug=True)
