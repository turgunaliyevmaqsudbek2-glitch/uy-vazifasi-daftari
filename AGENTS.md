# AGENTS.md — Uy Vazifasi Daftari

## Loyiha haqida
Bu loyiha **Uy vazifasi daftari** dasturi bo'lib, foydalanuvchilarga uy vazifalarini (fan, topshiriq matni, muddat, holat) qo'shish, tahrirlash, bajarilgan deb belgilash va o'chirish imkonini beradi.

## Asosiy texnologiyalar
- **Ma'lumotlar bazasi:** SQLite (`homework.db` yoki `data/homework.db`)
- **Versiya nazorati:** Git va GitHub
- **Til / Stek:** Loyiha talabiga qarab (masalan, Python + FastAPI/Flask + HTML/CSS/JS yoki Node.js)

## Loyiha tuzilishi (tavsiya etilgan)
- `AGENTS.md` — Agentlar va dasturchilar uchun loyiha qoidalari
- `README.md` — Loyiha haqida umumiy ma'lumot va ishga tushirish qo'llanmasi
- `.gitignore` — `*.db`, `__pycache__/`, `.env`, `node_modules/` kabi fayllarni Git'dan chiqarish
- `src/` yoki `app/` — Asosiy dastur kodi va SQLite bilan ishlash moduli

## Qoidalar
1. **SQLite xavfsizligi:** Barcha SQL so'rovlar parametrlangan (`?` placeholder) bo'lishi shart (SQL injection'dan himoya).
2. **Ma'lumotlar bazasi fayli:** `.db` fayllar GitHub'ga yuklanmaydi (`.gitignore` ga qo'shiladi), lekin jadval yaratish skripti (`schema.sql` yoki kod ichidagi `init_db`) doim repository'da bo'ladi.
3. **Kod sifati:** Funksiyalar qisqa, tushunarli va yagona vazifali bo'lishi kerak.
4. **Git:** Har bir mantiqiy o'zgarish alohida, tushunarli commit xabari bilan saqlanadi.
