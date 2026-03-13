import random
import string
uzunluk = 6
karakterler = string.ascii_letters + string.digits
sifre = "".join(random.choice(karakterler) for i in range( uzunluk))
print("Oluşturulan Şifre: ", sifre)