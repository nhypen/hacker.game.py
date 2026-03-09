import random
import time

print("=== HACKER TERMINAL v1.0 ===")
print("Witaj w systemie.")
print("Twoim celem jest zdobycie dostępu do serwera.\n")

while True:

    print("\nWybierz akcję:")
    print("1 - Skanuj system")
    print("2 - Omiń firewall")
    print("3 - Złam hasło")
    print("4 - Wyjdź")

    wybor = input("\nTwój wybór: ")

    if wybor == "1":
        print("\nSkanowanie systemu...")
        time.sleep(2)

        porty = [21, 22, 80, 443, 8080]
        port = random.choice(porty)

        print("Znaleziono otwarty port:", port)

    elif wybor == "3":
        print("\nOmijanie firewall...")
        time.sleep(2)

        sukces = random.choice([True, False])

        if sukces:
            print("Firewall ominięty!")
        else:
            print("Firewall zablokował próbę.")

    elif wybor == "3":
        print("\nŁadowanie hasła...")
        time.sleep(2)

        hasla = ["X9A7K", "ADMIN123", "ZX_9921", "ROOT777", "ACCCESS_GRANTED"]
        haslo = random.choice(hasla)

        print("Hasło znalezione:", haslo)
        print("Dostęp przyznany!")

    elif wybor == "4":
        print("\nWylogowano z systemu.")
        break

    else:
        print("\nNieznana komenda.")