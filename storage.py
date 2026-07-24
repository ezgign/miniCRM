# JSON kayit ve okuma musteri verilir ya da istenir
import json
from customer_model import Customer, Note
from dataclasses import asdict



FILE_NAME = "customers.json"


def save_customers(customers):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(
            [
                # customer.__dict__ #list comprehension. Dataclassin icindeki bilgileri dictionary yapar cunku json dictionaryden anlar
                asdict(customer) #bir dataclassi ve icindeki diger dataclassları otomatik olarak dictionarye cevirir.
                for customer in customers
            ],
            file,
            indent=4,
            ensure_ascii=False
        )



def load_customers() -> list[Customer]: #bu fonksiyon Customer listesi dondurur
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)

            """
            return [
                Customer(**item) #**kwargs istedigimiz kadar parametreyi key-value sekilde ekleyebiliriz
                for item in data
            ]  #okudu ve customer veri tipine donusturdu
            """

            customers = []

            for item in data:

                notes = [
                    Note(**note)
                    for note in item.get("notes", [])
                ]

                customer = Customer(
                    id=item["id"],
                    name=item["name"],
                    phone=item["phone"],
                    email=item["email"],
                    notes=notes
    )

                customers.append(customer)

            return customers

    except FileNotFoundError:
        return []