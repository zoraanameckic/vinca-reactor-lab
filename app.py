
import matplotlib.pyplot as plt

print("PROGRAM ZA ANALIZU I GRAFICKO PRACENJE PARAMETARA ISTRAZIVACKIH REAKTORA RA I RB")
print("1 - RA")
print("2 - RB")

izbor = input("Izaberi reaktor: ")

if izbor == "1":
    naziv = "RA"
    snaga_ref = 6500
    fluks_ref = 1e14
    moderator = "Teska voda"
    rashladno = "Teska voda"

elif izbor == "2":
    naziv = "RB"
    snaga_ref = 10
    fluks_ref = 1e11
    moderator = "Teska voda"
    rashladno = "Nije navedeno kao primarni rashladni sistem"

else:
    print("Pogresan izbor!")
    exit()

snaga = snaga_ref
fluks = fluks_ref

kolicina_moderatora = None
kolicina_rashladnog = None
reaktivnost = None
neutroni = None

istorija_snage = [snaga]
istorija_fluksa = [fluks]
istorija_reaktivnosti = [float("nan")]

korak = 0

while True:

    print("\n-------------------------")
    print("REAKTOR", naziv)
    print("-------------------------")

    print("1 - Promeni snagu")
    print("2 - Promeni neutronski fluks")
    print("3 - Promeni kolicinu moderatora")
    print("4 - Promeni kolicinu rashladnog sredstva")
    print("5 - Unesi reaktivnost")
    print("6 - Unesi broj neutrona po fisiji")
    print("7 - Prikazi grafik")
    print("8 - Zavrsi")

    izbor = input("Izaberi: ")

    if izbor == "1":

        nova = float(input("Nova snaga u kW: "))

        if nova <= 0:
            print("Vrednost mora biti pozitivna!")
            continue

        snaga = nova

        # Priblizna proporcionalna veza
        fluks = fluks_ref * snaga / snaga_ref

    elif izbor == "2":

        nova = float(input("Novi neutronski fluks: "))

        if nova <= 0:
            print("Vrednost mora biti pozitivna!")
            continue

        fluks = nova

        snaga = snaga_ref * fluks / fluks_ref

    elif izbor == "3":

        kolicina_moderatora = float(
            input("Unesi kolicinu moderatora: ")
        )

        print("Kolicina je zabelezena.")
        print("Uticaj na reaktivnost nije izracunat.")

    elif izbor == "4":

        kolicina_rashladnog = float(
            input("Unesi kolicinu rashladnog sredstva: ")
        )

        print("Kolicina je zabelezena.")
        print("Uticaj na ostale parametre nije izracunat.")

    elif izbor == "5":

        reaktivnost = float(
            input("Unesi izmerenu reaktivnost u pcm: ")
        )

        if reaktivnost < 0:
            print("Potkriticno stanje prema unetoj vrednosti.")
        elif reaktivnost > 0:
            print("Nadkriticno stanje prema unetoj vrednosti.")
        else:
            print("Kriticno stanje prema unetoj vrednosti.")

    elif izbor == "6":

        neutroni = float(
            input("Unesi broj neutrona po fisiji: ")
        )

        print("Vrednost je zabelezena.")
        print("Nije izracunat uticaj na reaktivnost.")

    elif izbor == "7":

        plt.figure(figsize=(9, 5))

        plt.subplot(2, 1, 1)
        plt.plot(istorija_snage, marker="o",
                 label="Snaga (kW)")
        plt.plot(istorija_fluksa, marker="s",
                 label="Fluks (numericke vrednosti)")
        plt.legend()
        plt.grid()

        plt.subplot(2, 1, 2)
        plt.plot(istorija_reaktivnosti, marker="o",
                 label="Uneta reaktivnost")
        plt.axhline(0, color="red", linestyle="--")
        plt.legend()
        plt.grid()

        plt.xlabel("Koraci eksperimenta")
        plt.tight_layout()
        plt.show()

        continue

    elif izbor == "8":

        print("Eksperiment je zavrsen.")
        break

    else:

        print("Pogresan izbor!")
        continue

    korak = korak + 1

    istorija_snage.append(snaga)
    istorija_fluksa.append(fluks)

    if reaktivnost is None:
        istorija_reaktivnosti.append(float("nan"))
    else:
        istorija_reaktivnosti.append(reaktivnost)

    print("\nNOVO STANJE")
    print("-------------------------")
    print("Reaktor:", naziv)
    print("Snaga:", snaga, "kW")
    print("Neutronski fluks:", fluks)
    print("Moderator:", moderator)
    print("Rashladno sredstvo:", rashladno)
    print("Kolicina moderatora:", kolicina_moderatora)
    print("Kolicina rashladnog sredstva:", kolicina_rashladnog)
    print("Reaktivnost:", reaktivnost)
    print("Neutroni po fisiji:", neutroni)
    print("-------------------------")
    print("Fluks i snaga povezani su")
    print("pribliznom proporcionalnom procenom.")
