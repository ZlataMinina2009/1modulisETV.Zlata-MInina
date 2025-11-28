import math

def aprekinat_laminata_izmaksas(
    istabas_garums,
    istabas_platums,
    delis_garums,
    delis_platums,
    cena_par_deli,
    rezerve_proc
):
    """
    Aprēķina:
    - istabas platību
    - nepieciešamo lamināta platību ar rezervi
    - nepieciešamo plākšņu skaitu (noapaļots uz augšu)
    - kopējās lamināta izmaksas
    """
    # Istabas platība m²
    istabas_platiba = istabas_garums * istabas_platums

    # Nepieciešamā platība ar rezervi
    nepieciesama_platiba = istabas_platiba * (1 + rezerve_proc / 100)

    # Vienas plāksnes platība m²
    delis_platiba = delis_garums * delis_platums

    # Nepieciešamo plākšņu skaits (noapaļojam uz augšu)
    delu_skaits = math.ceil(nepieciesama_platiba / delis_platiba)

    # Kopējās izmaksas EUR
    izmaksas = delu_skaits * cena_par_deli

    return istabas_platiba, nepieciesama_platiba, delu_skaits, izmaksas


def main():
    print("Lamināta izmaksu kalkulators")
    print("---------------------------")

    # Ievade no lietotāja
    cena_par_deli = float(input("Ievadi lamināta cenu par vienu plāksni (EUR): "))
    istabas_garums = float(input("Ievadi istabas garumu metros: "))
    istabas_platums = float(input("Ievadi istabas platumu metros: "))
    delis_garums = float(input("Ievadi lamināta plāksnes garumu metros: "))
    delis_platums = float(input("Ievadi lamināta plāksnes platumu metros: "))
    rezerve_proc = float(input("Ievadi rezervi atkritumiem (%): "))

    # Aprēķins
    istabas_platiba, nepieciesama_platiba, delu_skaits, izmaksas = aprekinat_laminata_izmaksas(
        istabas_garums,
        istabas_platums,
        delis_garums,
        delis_platums,
        cena_par_deli,
        rezerve_proc
    )

    # Izvade
    print()
    print(f"Istabas platība: {istabas_platiba:.2f} m²")
    print(f"Nepieciešamā lamināta platība (ar rezervi): {nepieciesama_platiba:.2f} m²")
    print(f"Nepieciešamais plākšņu skaits: {delu_skaits}")
    print(f"Kopējās lamināta izmaksas: {izmaksas:.2f} EUR")


if __name__ == "__main__":
    main()
