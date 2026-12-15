# Uy Vazifalari Daftari

Uy vazifalarini SQLite (`vazifalar.db`) ma'lumotlar bazasida saqlaydigan terminal (CLI) dasturi.

## Dastur nima qiladi?
- `vazifalar.db` bazasida `vazifalar` jadvalini (`id`, `fan`, `vazifa`, `muddat`, `bajarildi`) yaratadi.
- `while True` menyu orqali vazifa qo'shish, ro'yxatni ko'rish, bajarildi deb belgilash, o'chirish va chiqish imkonini beradi.
- Noto'g'ri kiritishlarda (harf yoki bo'sh Enter) dastur yiqilmaydi.

## Qanday ishga tushiriladi?
```bash
py main.py
```

## Men nimani o'rgandim
- Python'da `sqlite3` orqali ma'lumotlar bazasiga ulanish, `INSERT`, `SELECT`, `UPDATE` va `DELETE` so'rovlarini parametrlangan (`?`) tarzda yozishni.
- `try/except` yordamida foydalanuvchi kiritishidagi xatolarni ushlashni.
- Git va GitHub'da `.gitignore` ishlatish va mantiqiy commitlar qilishni.
