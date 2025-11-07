'''
    Requisitos:
        pip install transformers torch

'''

from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

# Carga el modelo en español
MODEL_NAME = "emre/spanish-dialoGPT"
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
model.eval()

def generar_respuesta(history_ids, usuario_text, max_length=1000):
    # Tokeniza la entrada del usuario
    new_input_ids = tokenizer.encode(usuario_text + tokenizer.eos_token, return_tensors="pt")

    # Concatenamos con el historial si existe
    if history_ids is None:
        bot_input_ids = new_input_ids
    else:
        bot_input_ids = torch.cat([history_ids, new_input_ids], dim=-1)

    # Generación de respuesta
    with torch.no_grad():
        output_ids = model.generate(
            bot_input_ids,
            max_length=bot_input_ids.shape[-1] + 50,
            pad_token_id=tokenizer.eos_token_id,
            do_sample=True,        # sampling aleatorio
            top_k=50,              # top-k sampling
            top_p=0.95,            # nucleus sampling
            temperature=0.7,       # control de creatividad
            eos_token_id=tokenizer.eos_token_id
        )

    # Extrae solo la parte nueva de la respuesta
    respuesta_ids = output_ids[:, bot_input_ids.shape[-1]:]
    respuesta = tokenizer.decode(respuesta_ids[0], skip_special_tokens=True)

    # Retornamos la respuesta y el historial actualizado
    return respuesta.strip(), output_ids

def main():
    print("🤖 Chatbot en español (DialoGPT). Escribe 'salir' para terminar.\n")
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
