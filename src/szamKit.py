import random

def comparator(randomszam, tipp):
    if(randomszam > tipp):
        print("Túl sok, faszos!")
    elif(randomszam < tipp):
        print("Túl kevés, faszos")

def jatek(randomszam, eletek):
    talalat=False
    while(eletek != 0 or talalat == False):
        print("Tippelj egy számot: ")
        tipp = input()
        comparator(randomszam, tipp)
        if(tipp == randomszam):
            talalat = True
            print("Gratulálok faszos eltaláltad, csokoljam a pöpösöd!")
        else:
            eletek -= 1
            print(f"Teso ez most nem jött össze, ennyiszer próbálkozhatsz meg!: {eletek}")

def main():
    print("Szevasz a szám tippelő játékba.")
    randomszam = random.randint(1,100)
    print("Választod a könnyű incel utat vagy igazi Chad leszel? easy/hard")
    valasztas = input()

    
    