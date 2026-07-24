from storage import save_customers  #storage.py dosyasındaki save_customers fonksiyonunu bana getir
from customer_model import Customer 
from typing import Optional
import uuid
from datetime import datetime
from customer_model import Customer, Note

#type hint (degsiken veya fonk hangi veri tipini barındırdıgını gösterir)
def add_customer(customers: list[Customer]) -> None: #type hint ile customers degiskeni Customer objeleri iceren bir listedir
#customers Customer listesini alir ve geri deger dondurmez
    print("New Customer")
    try:

        name = input("Ad: ")
        phone = input("Telefon: ")
        email = input("Email: ")

        validate_customer(
            name,
            phone,
            email,
        )

    except ValueError as error:

        print(f"\nHata: {error}")

        return

   

    """
    # Dictionary olusturuldu. Bir musterinin tum bilgileri bir degiskende tutulmasi icin
    customer = { 
        "id": len(customers) + 1,
        "name":name,
        "phone":phone,
        "email":email
    }
    """

    customer = Customer(
    id=str(uuid.uuid4()),
    name=name,
    phone=phone,
    email=email,
    )
  
    customers.append(customer) #rame kaydediyoruz

    save_customers(customers) #jsona kaydediyoruz

    print("Musteri basariyla eklendi")


def list_customers(customers: list[Customer]) -> None:
    print("Musteri Listesi")

    musteri_sayisi=len(customers)

    if musteri_sayisi == 0: # hic musteri yoksa listelemeye calismasin
        print("Kayitli musteri bulunamadi..")
        return  # fonksiyonu bitir calismana gerek yok artik
    
    print("=" * 40)
    # enumerate() hem sira numarasini hem de musteriyi verir.
    for index, customer in enumerate(customers, start=1):
        print(f"\nMüşteri {index}")
        print(f"ID : {customer.id}")
        print(f"Ad : {customer.name}")
        print(f"Telefon : {customer.phone}")
        print(f"Email : {customer.email}")   
        print("Notlar:")

        if not customer.notes:
            print("Henüz not eklenmemiş.")

        for note in customer.notes:
            print(f"- {note.date}")
            print(f"  {note.text}")

    print("=" * 40)

def search_customer(customers: list[Customer]) -> None:
    print("Musteri Ara")

    search= input("\nAdi giriniz ").lower()

    found=False

    for customer in customers:
        if search in customer.name.lower():
            print("Musteri bulundu")

            print(f"ID: {customer.id}")
            print(f"Ad: {customer.name}")
            print(f"Telefon: {customer.phone}")
            print(f"Email: {customer.email}")
            print("Notlar:")

            if not customer.notes:
                print("Henüz not eklenmemiş.")

            for note in customer.notes:
                print(f"- {note.date}")
                print(f"  {note.text}")

        found=True

    if not found:
        print("Musteri bulunamadi")

def delete_customer(customers: list[Customer]) -> None:

    print("\nMusteri Silme Islemi")

    try:
        customer_id = input("Silinecek musteri ID: ")
        

    except ValueError:
        print("Lutfen sayi giriniz.")
        return


    for customer in customers:

        if customer.id == customer_id:

            customers.remove(customer)

            save_customers(customers)

            print("Musteri silindi")

            return


    print("Müşteri bulunamadı.")

def musteri_sayisi(customers: list[Customer]) -> None:
    total_musteri = len(customers)
    print(f"Total Musteri Sayisi: {total_musteri}")



def update_customer(customers: list[Customer]) -> None:

    print("\nMusteri Guncelleme")

    customer_id = input("Güncellenecek müşteri ID: ")


    for customer in customers:

        if customer.id == customer_id:

            print("Musteri bulundu.")

            customer.name = input(
                "Yeni isim: "
            )

            customer.phone = input(
                "Yeni telefon: "
            )

            customer.email = input(
                "Yeni email: "
            )

            customer.note = input(
                "Yeni note: "
            )


            save_customers(customers)

            print("Musteri guncellendi")

            return


    print("Musteri bulunamadi")

def add_note(customers: list[Customer]) -> None:

    print("\nNot Ekleme Islemi")

    customer_id = input("Müşteri ID: ")

    for customer in customers:

        if customer.id == customer_id:

            text = input("Not: ")

            new_note = Note(
                date=datetime.now().strftime("%d.%m.%Y %H:%M"),
                text=text
            )

            customer.notes.append(new_note)

            save_customers(customers)

            print("Not başarıyla eklendi.")

            return

    print("Müşteri bulunamadı.")




def validate_customer(
    name: str,
    phone: str,
    email: str
) -> None:

    if not name.strip():
        raise ValueError("İsim boş olamaz.") #hatayi kendimiz olsuturuyoruz raise ile

    if len(phone) < 10:
        raise ValueError("Telefon numarası çok kısa.")

    if "@" not in email:
        raise ValueError("Geçersiz email adresi.")