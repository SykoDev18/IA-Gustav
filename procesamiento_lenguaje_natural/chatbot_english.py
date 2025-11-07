'''

    Explicación:    

        DialoGPT es una opción habitual para chatbots basados en Transformer y hay múltiples tutoriales con ejemplos prácticos. 

        BlenderBot (encoder-decoder) es otra alternativa orientada a conversación; la documentación oficial de transformers tiene información sobre él. 

        Atención: la antigua ConversationalPipeline ha sido marcada como problemática/deprecada en algunos issues; 
        hoy es mejor usar el flujo de tokenización + generate o el pipeline de text-generation. 
        
    
    Requisitos:
        pip install transformers torch


    Notas prácticas:

        Mantengo history (ids tokenizados) para que el modelo vea el contexto. Si quieres conversación sin memoria pon history = None cada vez.

        Ajusta do_sample, top_k, top_p, temperature para respuestas más creativas o más conservadoras.

        Si trabajas en CPU lenta, usa microsoft/DialoGPT-small o haz quantización; en GPU te irá mucho mejor.


        🔹 1. do_sample

        Qué hace: Si está en True, activa la muestreo aleatorio de las palabras (tokens) en lugar de tomar siempre la de mayor probabilidad.

        Valores típicos: True o False.

        Ejemplo:

        do_sample=False → siempre elige la palabra más probable → respuestas repetitivas, seguras.

        do_sample=True → explora opciones menos probables → más creatividad.

        🔹 2. temperature

        Qué hace: Escala las probabilidades de las siguientes palabras.

        Valores típicos: entre 0.1 y 2.0.

        Interpretación:

        temperature=0.1 → muy conservador, casi siempre repite lo mismo.

        temperature=1.0 → equilibrado.

        temperature=1.5 o más → respuestas locas, arriesgadas, a veces incoherentes.

        🔹 3. top_k

        Qué hace: Limita la elección a las k palabras más probables en cada paso.

        Valores típicos: 0 (desactivado) o un entero, como 50.

        Ejemplo:

        top_k=0 → no limita, considera todo el vocabulario.

        top_k=50 → solo toma entre las 50 palabras más probables.

        Efecto: Reduce incoherencias pero mantiene algo de variación.

        🔹 4. top_p (nucleus sampling)

        Qué hace: En lugar de un número fijo de palabras como top_k, selecciona dinámicamente las palabras más probables cuya suma de probabilidades sea ≤ p.

        Valores típicos: entre 0.8 y 0.95.

        Ejemplo:

        top_p=0.9 → el modelo elegirá de un conjunto de palabras cuya probabilidad acumulada es 90%.

        Efecto: Más natural que top_k porque se adapta al contexto.

    
'''

from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

MODEL_NAME = "microsoft/DialoGPT-small"  # o "microsoft/DialoGPT-medium"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
model.eval()

def generar_respuesta(history_ids, usuario_text, max_length=1000):
    # tokeniza la entrada actual
    new_input_ids = tokenizer.encode(usuario_text + tokenizer.eos_token, return_tensors="pt")
    # concatena el historial (si existe) y la nueva entrada
    if history_ids is None:
        bot_input_ids = new_input_ids
    else:
        bot_input_ids = torch.cat([history_ids, new_input_ids], dim=-1)

    # genera respuesta
    with torch.no_grad():
        output_ids = model.generate(
            bot_input_ids,
            max_length=bot_input_ids.shape[-1] + 50,
            pad_token_id=tokenizer.eos_token_id,
            do_sample=True,
            top_k=50,
            top_p=0.95,
            temperature=0.7,
            eos_token_id=tokenizer.eos_token_id
        )

    # la parte nueva de la generación (respuesta del bot)
    respuesta_ids = output_ids[:, bot_input_ids.shape[-1]:]
    respuesta = tokenizer.decode(respuesta_ids[0], skip_special_tokens=True)
    # actualizamos el historial completo con la salida (para el siguiente turno)
    new_history_ids = output_ids
    return respuesta.strip(), new_history_ids

def main():
    print("Chatbot DialoGPT simple — escribe 'salir' para terminar\n")
    history = None
    while True:
        usuario = input("Tú: ").strip()
        if usuario.lower() in ("salir", "exit", "quit"):
            print("Bot: ¡Hasta luego!")
            break
        respuesta, history = generar_respuesta(history, usuario)
        print("Bot:", respuesta)

if __name__ == "__main__":
    main()
