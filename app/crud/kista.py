lista=[1,2,3,4,5]

lista.append(6)
lista.insert(0,0)
lista.pop(2)
lista.sort(reverse=True)

print(lista)

frutas = ['manzana', 'banana', 'naranja', 'uva', 'pera']
sub_lista=frutas[1:4]
frutas[frutas.index("naranja")]="Kiwi"
frutas.reverse()
print("Elementos 2-4:", sub_lista)
print("Lista final:", frutas)

numeros = [2, 5, 2, 8, 2, 9, 2, 1]
print(numeros.count(2))
print(numeros.index(8))
print (10 in numeros)

listaa=[1,2,3,4,5,6,7,8,9,10]

cuadrados=[ numero ** 2  for numero in listaa]
print(cuadrados)

pares=[count for count in listaa if count % 2 ==0]
print(pares)

palabras=['python', 'lista', 'ejercicio', 'programación']

Contador =[len(palabra) for palabra in palabras]
print(Contador)

lista1 = [1, 3, 5, 7, 9]
lista2 = [2, 4, 6, 8, 10]

nueva_lista=lista1+lista2
nueva_lista.sort()

comunes=list(set(nueva_lista))
comunes.sort()
print(comunes)

"""parte 6"""
matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
#1
elemento1=matriz[1][2]
print(elemento1)



#2
lista_plana = [elemento for fila in matriz for elemento in fila]
print("Matriz aplanada:", lista_plana)
#3
suma_final =[]
for sublista in matriz:
    suma_fila=sum(sublista)
    suma_final.append(suma_fila)

print("Suma de cada fila:", suma_final)  # [6, 15, 24]

suma_filas=[sum(fila) for fila in matriz]
print("Suma de filas:", suma_filas)



numerox=list(range(1,16))
del numerox[1::2]
print(numerox)