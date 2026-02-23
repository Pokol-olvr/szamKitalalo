import random

def comparator(randomszam, tipp):

    if(randomszam > tipp):
        print("Túl sok, faszos!")
    elif(randomszam < tipp):
        print("Túl kevés, faszos")

def jatek(randomszam, eletek):
    print(randomszam)
    talalat=True
    while(talalat == True):
        print("Tippelj egy számot: ")
        tipp = int(input())
        comparator(randomszam, tipp)
        if(tipp == randomszam):
            talalat = False
            print("Gratulálok faszos eltaláltad, csokoljam a pöpösöd!")
        else:
            eletek -= 1
            print(f"Teso ez most nem jött össze, ennyiszer próbálkozhatsz meg!: {eletek}")
        if(eletek == 0):
            print("Elfogyott az életed királyom de ne aggódj holnap is sütni fog még a nap!")
            talalat = False

def main():

    print("Szevasz a szám tippelő játékba.")
    randomszam = random.randint(1,100)
    print("Választod a könnyű incel utat vagy igazi Chad leszel? easy/hard")
    valasztas = input()

    if(valasztas == "easy"):
        eletek = 10
    else:
        eletek = 5

    jatek(randomszam,eletek)

main()