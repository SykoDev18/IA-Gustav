'''

    Tokenización en RoBERTa

        RoBERTa usa una variante del tokenizador de BERT llamada Byte-Pair Encoding (BPE).
        Este método divide las palabras en subunidades frecuentes, lo que le permite manejar:

        * Palabras nuevas o raras

        * Idiomas con muchas variantes morfológicas

        * Errores ortográficos o texto no estándar


    ¿Qué significa el símbolo Ġ?

        * El símbolo Ġ indica que antes del token había un espacio en blanco en el texto original.

'''

import torch
from transformers import AutoTokenizer, AutoModel

class TokenImportanceTransformer:
    def __init__(self, model_name="cardiffnlp/twitter-roberta-base-sentiment-latest"):
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModel.from_pretrained(model_name, output_attentions=True)
        self.model.eval()  # modo evaluación

    def get_tokens(self, text):
        """Devuelve los tokens del texto"""
        encoded_input = self.tokenizer(text, return_tensors="pt")
        tokens = self.tokenizer.convert_ids_to_tokens(encoded_input["input_ids"][0])
        return tokens, encoded_input

    def get_importance(self, encoded_input):
        """Calcula la importancia de cada token usando la atención promedio de la última capa"""
        with torch.no_grad():
            outputs = self.model(**encoded_input)
        attentions = outputs.attentions[-1]  # última capa
        attention_mean = attentions.mean(dim=1)  # promedio sobre cabezas de atención
        importance = attention_mean[0, 0, :]  # atención hacia token [CLS]
        importance = importance / importance.sum()  # normalizar
        return importance.tolist()

    def analyze_text(self, text):
        tokens, encoded_input = self.get_tokens(text)
        importance = self.get_importance(encoded_input)
        return list(zip(tokens, importance))


# --- USO ---
input_text = "I love using Transformers for NLP tasks!"
transformer = TokenImportanceTransformer()
result = transformer.analyze_text(input_text)

for tok, score in result:
    print(f"{tok:15} --> {score:.3f}")
