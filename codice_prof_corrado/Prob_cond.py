#versione semplice 

re = 4
figure = 12

probabilita = re / figure
print(probabilita)


mazzo = {
    "Fante": 4,
    "Donna": 4,
    "Re": 4
}

casi_favorevoli = mazzo["Re"]
casi_possibili = sum(mazzo.values())

probabilita = casi_favorevoli / casi_possibili
print(probabilita)


