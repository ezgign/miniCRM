from storage import load_customers

from customer import (
    add_customer,
    list_customers,
    search_customer,
    update_customer,
    delete_customer,
    musteri_sayisi,
    add_note
)
from menu import show_menu

from customer import (
    add_customer,
    list_customers,
    search_customer,
    update_customer,
    delete_customer,
    musteri_sayisi
)



customers = load_customers()



while True:

    show_menu()

    choice = input("Seçiminiz: ")


    if choice == "1":

        add_customer(customers)


    elif choice == "2":

        list_customers(customers)


    elif choice == "3":

        search_customer(customers)

    elif choice == "4":

        update_customer(customers)

    elif choice == "5":

        delete_customer(customers)

    elif choice == "6":
        musteri_sayisi(customers)

    elif choice == "7":

        add_note(customers)

    elif choice == "0":

        print("Program kapatiliyor...")
        break

    else:

        print("Gecersiz secim")