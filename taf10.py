mois=-1
while mois<1 or mois > 12:
    mois=int(input("saisir un mois : "))
if mois==12 or mois ==1 or mois== 2:
    print("HIVER")
elif mois==3 or mois ==4 or mois ==5:
    print("PRINTEMPS")
elif mois==6 or mois==7 or mois== 8:
    print("ETE")
elif mois== 9 or mois==10 or mois ==11:
    print("AUTOMNE")
else:
    print("INVALIDE")

