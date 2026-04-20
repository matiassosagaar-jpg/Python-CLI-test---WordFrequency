import argparse

def main():
    parser = argparse.ArgumentParser()
    
    parser.add_argument("filename")
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--min-length", type=int, default=1)
    parser.add_argument("--output", type=str)
    parser.add_argument("--verbose", action="store_true")

    args = parser.parse_args()

    with open(args.filename) as f:
        lines = [line.strip().lower() for line in f] #eliminando los espacios iniciales/finales y endlines de cada linea y 
                                                    #pasandola a lowercase
    words_list = []
    
    for line in lines:
        #Reemplazar delimitadores por espacios
        for delimiter in [",", ";", ".", ":", "_", "-"]:
            line = line.replace(delimiter, " ")
        #añadir la lista de strings generadas por splits a la lista de palabras
        words_list.extend(line.split())

    words = {}

    for word in words_list:
        # reviso si el largo de la palabra corresponde con el largo minimo establecido
        if len(word) >= args.min_length:
            #si es así, aumento el contador de dicha palabra en el diccionario
            words[word] = words.get(word, 0) + 1 # .get(str, default) verifica que si no existe, antes cree la key en el dict
    #Hago una lista de tuplas (lo que devuelve word.items(), ordenadas de mayor a menor (reversed) por el segundo elemento de la tupla (original value))
    sorted_words = sorted(words.items(), key=lambda item: item[1], reverse=True)

    output_lines = []
    #Aquí i representa el indice de la lista sorted words, por ende es el "indice" de la key 
    for i, (word, count) in enumerate(sorted_words): #enumerate devuelve un tuple de (indice, elemento) en cada iteración
        if i >= args.top: # si sobrepasa el tope de elementos que le pase, deja de añadir a output_lines las palabras
            break
        output_lines.append(f"{word}: {count}")

    if args.output: # si se pasó una archivo para escribirle los resultados
        with open(args.output, "w") as f: #lo abre y, uniendo los elementos de output_lines con un salto de linea, escribe todo output_lines en el
            f.write("\n".join(output_lines))
    else:   # de lo contrario, simplemente lo imprime en la terminal
        print("\n".join(output_lines))


if __name__ == "__main__":
    main()


