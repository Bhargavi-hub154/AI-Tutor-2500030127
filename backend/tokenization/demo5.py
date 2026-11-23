corpus = {
    "play":5,
    "playing":3,
    "player":2
}
print("Corpus:",corpus)
print("Length of corpus:",len(corpus))
for k in corpus.keys():#to print the keys of the corpus 
    print(k)

for v in corpus.values():#to print the values of the corpus
    print(v)

for [k,v] in corpus.items():#to print the key and value of the corpus
    print(k,v)