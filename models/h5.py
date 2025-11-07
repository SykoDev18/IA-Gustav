import tensorflow as tf
model = tf.keras.models.load_model("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\models\\cnn_mnist.h5")  # ajusta la ruta
model.summary()
# ejemplo de predicción
# preds = model.predict(x_test)