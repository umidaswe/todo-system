waziypalar = {
    "Uy jumısın islew": "Orınlanbadı",
    "Kitap oqıw": "Orınlandı",
    "Xananı jıynastırıw": "Orınlanbadı",
}


def menyu_kórsetiw():
    print("1. Waziypalar")
    print("2. Waziypa qosıw")
    print("3. Orınlandı dep belgilew")
    print("4. Waziypanı óshiriw")
    print("5. Shıǵıw")


def waziypalardı_kórsetiw():
    if len(waziypalar) == 0:
        print("Waziypalar joq")
    else:
        print("--- WAZIYPALAR ---")
        for waziypa, jaǵday in waziypalar.items():
            print(f"{waziypa} - {jaǵday}")


def waziypa_qosıw():
    waziypa = input("Jańa waziypa atı: ")
    if waziypa in waziypalar:
        print("Bul waziypa bar")
    else:
        waziypalar[waziypa] = "Orınlanbadı"
        print("Waziypa qosıldı!")


def waziypanı_belgilew():
    waziypa = input("Waziypa atı: ")
    if waziypa in waziypalar:
        waziypalar[waziypa] = "Orınlandı"
        print("Jaraysız!")
    else:
        print("Bunday waziypa joq")


def waziypanı_óshiriw():
    waziypa = input("Óshiriletuǵın waziypa atı: ")
    if waziypa in waziypalar:
        del waziypalar[waziypa]
        print("Waziypa óshirildi!")
    else:
        print("Bunday waziypa joq")


def todo():
    while True:
        menyu_kórsetiw()
        try:
            tańlaw = int(input("Tańlań (1-5): "))
        except ValueError:
            print("Tek san kirgiziń!")
            continue

        match tańlaw:
            case 1:
                waziypalardı_kórsetiw()
            case 2:
                waziypa_qosıw()
            case 3:
                waziypanı_belgilew()
            case 4:
                waziypanı_óshiriw()
            case 5:
                break
            case _:
                print("Qaytadan kiritin")


todo()
