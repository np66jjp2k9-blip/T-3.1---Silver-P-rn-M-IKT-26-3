# coding: cp1257

while True:
    print("Vali ülesanne 1-31, 0-väljumiseks:")
    valik = input("Sisesta valik: ")
    if valik == "1":
        print("Ülesanne 1")
        print("1. For")
        print("2. While")
        print("3. While True")
        tsykkel = input("Vali tsükkel: ")
        taisarvud = 0
        if tsykkel == "1":
            for i in range(15):
                try:
                    arv = float(input(f"Sisesta {i+1}. arv: "))
                    if arv.is_integer():
                        taisarvud += 1
                except ValueError:
                    print("Sisesta arv!")
        elif tsykkel == "2":
            i = 0
            while i < 15:
                try:
                    arv = float(input(f"Sisesta {i+1}. arv: "))
                    if arv.is_integer():
                        taisarvud += 1
                except ValueError:
                    print("Sisesta arv!")
                i += 1
        elif tsykkel == "3":
            i = 0
            while True:
                try:
                    arv = float(input(f"Sisesta {i+1}. arv: "))
                    if arv.is_integer():
                        taisarvud += 1
                except ValueError:
                    print("Sisesta arv!")
                i += 1
                if i >= 15:
                    break
        else:
            print("Vale tsükli valik.")
        if tsykkel in ("1", "2", "3"):
            print(f"Täisarve oli kokku: {taisarvud}")
    elif valik == "2":
        print("Ülesanne 2")
        print("1. For")
        print("2. While")
        print("3. While True")
        tsykkel = input("Vali tsükkel: ")
        summa = 0
        try:
            A = int(input("Sisesta arv A: "))
            if A < 1:
                print("A peab olema positiivne täisarv.")
            elif tsykkel == "1":
                for i in range(1, A + 1):
                    summa += i
                print(f"Summa on: {summa}")

            elif tsykkel == "2":
                i = 1
                while i <= A:
                    summa += i
                    i += 1
                print(f"Summa on: {summa}")

            elif tsykkel == "3":
                i = 1
                while True:
                    summa += i
                    i += 1
                    if i > A:
                        break
                print(f"Summa on: {summa}")
            else:
                print("Vale tsükli valik.")
        except ValueError:
            print("Sisesta täisarv!")
    elif valik == "3":
        print("Ülesanne 3")
        print("1. For")
        print("2. While")
        print("3. While True")
        tsykkel = input("Vali tsükkel: ")
        korrutis = 1
        if tsykkel == "1":
            for i in range(8):
                try:
                    arv = float(input(f"Sisesta {i+1}. arv: "))
                    if arv > 0:
                        korrutis *= arv
                except ValueError:
                    print("Sisesta arv!")
        elif tsykkel == "2":
            i = 0
            while i < 8:
                try:
                    arv = float(input(f"Sisesta {i+1}. arv: "))
                    if arv > 0:
                        korrutis *= arv
                except ValueError:
                    print("Sisesta arv!")
                i += 1
        elif tsykkel == "3":
            i = 0
            while True:
                try:
                    arv = float(input(f"Sisesta {i+1}. arv: "))
                    if arv > 0:
                        korrutis *= arv
                except ValueError:
                    print("Sisesta arv!")
                i += 1
                if i >= 8:
                    break
        else:
            print("Vale tsükli valik.")

        if tsykkel in ("1", "2", "3"):
            print(f"Korrutis on: {korrutis}")
    elif valik == "4":
        print("Ülesanne 4")
        print("1. For")
        print("2. While")
        print("3. While True")
        tsykkel = input("Vali tsükkel: ")
        if tsykkel == "1":
            for i in range(10, 21):
                print(f"{i} ruut on {i**2}")
        elif tsykkel == "2":
            i = 10
            while i <= 20:
                print(f"{i} ruut on {i**2}")
                i += 1
        elif tsykkel == "3":
            i = 10
            while True:
                print(f"{i} ruut on {i**2}")
                i += 1
                if i > 20:
                    break
        else:
            print("Vale tsükli valik.")
    elif valik == "0":
        print("Väljun programmist.")
        break
    else:
        print("Vale valik, proovi uuesti.")