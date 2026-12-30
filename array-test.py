Zahlen = [10,5,24,100,24,12,31,15,16,90,55,50,25,10]

# Loope durch das Array, gib alle Zahlen aus, welche größer als 50 sind

# Loope durch das Array, gib alle Zahlen aus, welche kleiner als 50 sind

# gib alle zahlen aus, die restlos durch 2 Teilbar sind

for i in Zahlen:
    if i >= 50:
        print("groß", i)  

input("nächste aufgabe: ")    

for i in Zahlen:
    if i < 50:
        print("klein", i)
        
input("nächste aufgabe? ") 

for i in Zahlen:
    if i % 2 == 0:
        print(i)