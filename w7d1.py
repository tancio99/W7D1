#scrivi una funzione che data in ingresso una lista A contenente n parole,
#restituisca in output una lista B di interi che rappresentano la lunghezza delle parole contenute in A


 # Definizione della funzione che prende in input una lista di stringhe
def conteggio_lettere(lista):
    # Creo una lista vuota per i risultati
    output = []
    # Scorre ogni parola nella lista
    for elemento in lista:
         # Calcolo la lunghezza (numero di caratteri) della parola
        lunghezza = len(elemento)
        # Aggiungo la lunghezza calcolata alla lista 'output'
        output.append(lunghezza)
    # Restituisco la lista finale con tutte le lunghezze
    return output

 # Definisco una lista di stringhe
l1 = ["corso", "online", "cyber", "security"]
 # Chiamo la funzione e stampo il risultato
print(conteggio_lettere (l1))
