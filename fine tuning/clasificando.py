from transformers import pipeline

clf = pipeline("text-classification", model="./spam_classifier", tokenizer="./spam_classifier")

#ham ejemplo
print(clf("Go until jurong point, crazy.. Available only in bugis n great world la e buffet... Cine there got amore wat..."))  

#spam ejemplo
print(clf("XXXMobileMovieClub: To use your credit, click the WAP link in the next txt message or click here>> http://wap. xxxmobilemovieclub.com?n=QJKGIGHJJGCBL"))  

