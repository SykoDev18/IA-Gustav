from transformers import pipeline

# Load a sentiment analysis pipeline
# The model "distilbert-base-uncased-finetuned-sst-2-english" is trained for sentiment classification
sentiment_pipeline = pipeline("sentiment-analysis")

# Example sentences
sentences = [
    "I love teaching, it's so rewarding!",
    "This computer keeps crashing, I hate it!",
    "The movie was okay, not the best but not terrible either.",
    "Me gusta la papaya :D."
]

# Run sentiment analysis
results = sentiment_pipeline(sentences)

# Show results
for sentence, result in zip(sentences, results):
    print(f"Text: {sentence}")
    print(f"Label: {result['label']}, Score: {result['score']:.4f}\n")
