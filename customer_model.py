#bir musterinin nasil gorunecegini tanimlayacagiz

from dataclasses import dataclass, field

@dataclass
class Note:
    date: str
    text: str


@dataclass  # decorator
class Customer: # kendi veri tipimizi olsuturduk
    id: str
    name: str
    phone: str
    email: str
    notes: list[Note] = field(default_factory=list) #tüm musteriler ayni listeyi paylasmasin her Customer oluşturuldugunda yeni bos bir liste oluşturmasi icin


