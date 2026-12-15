# AGENTS.md — Uy Vazifalari Daftari

## Qoidalar
1. **Izohlar o'zbekcha:** Kod ichidagi barcha izohlar va foydalanuvchiga chiqadigan xabarlar o'zbek tilida yozilsin.
2. **Baza va jadval nomi:** Ma'lumotlar bazasi fayli `vazifalar.db`, asosiy jadval nomi esa `vazifalar` (`id`, `fan`, `vazifa`, `muddat`, `bajarildi`) bo'lsin.
3. **Xatolarni yashirmaslik:** Xatolar (`try/except`) jim yashirilmasin, foydalanuvchiga tushunarli xabar chiqarilsin; `UPDATE` va `DELETE` so'rovlarida doim `WHERE` ishlatilsin.
4. **Ishga tushirmaslik:** Kod yozilgandan keyin dasturni o'zboshimchalik bilan fonda ishga tushirmaslik, foydalanuvchi o'zi `py main.py` orqali tekshiradi.
