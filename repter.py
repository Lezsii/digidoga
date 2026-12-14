s = 0
m = 0
l = 0
csomag = 1




while csomag > 0:
    csomag = float(input("Hány kg a csomag?"))
    if csomag == 0:
        break
    else:
        if csomag > 0 and csomag <= 5:
            s+= 1
            print("Csomag hozzáadva S-hez.")
        elif csomag > 5 and csomag <= 15:
            m += 1
            print("Csomag hozzáadva M-hez.")
        elif csomag > 15  and csomag <= 30:
            l += 1
            print("Csomag hozzáadva L-hez.")
        else:
            print("Elutasítva.") 

        print(f"Csomagok:\nSmall: {s}\nMedium: {m}\nLarge: {l}")





