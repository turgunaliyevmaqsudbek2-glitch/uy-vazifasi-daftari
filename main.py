import sqlite3

BAZA_NOMI = "vazifalar.db"


def baza_yaratish() -> None:
    """Ma'lumotlar bazasida vazifalar jadvalini yaratadi."""
    # Bazaga yozishning 4 qadami: 1) ulanish, 2) cursor, 3) execute, 4) commit va yopish
    ulanish = sqlite3.connect(BAZA_NOMI)
    kursor = ulanish.cursor()
    kursor.execute(
        """
        CREATE TABLE IF NOT EXISTS vazifalar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fan TEXT NOT NULL,
            vazifa TEXT NOT NULL,
            muddat TEXT,
            bajarildi INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    ulanish.commit()
    ulanish.close()


def vazifa_qoshish() -> None:
    """Yangi uy vazifasini bazaga qo'shadi."""
    fan = input("Fan nomi: ").strip()
    vazifa = input("Vazifa matni: ").strip()
    muddat = input("Muddat (masalan, 2026-12-20, ixtiyoriy): ").strip()

    if not fan or not vazifa:
        print("Xato: Fan nomi va vazifa matni bo'sh bo'lishi mumkin emas.")
        return

    ulanish = sqlite3.connect(BAZA_NOMI)
    kursor = ulanish.cursor()
    kursor.execute(
        "INSERT INTO vazifalar (fan, vazifa, muddat) VALUES (?, ?, ?)",
        (fan, vazifa, muddat if muddat else None),
    )
    ulanish.commit()
    ulanish.close()
    print("Vazifa muvaffaqiyatli qo'shildi.")


def royxatni_korish() -> list[tuple]:
    """Barcha vazifalarni bazadan o'qib, ekranga chiqaradi va ro'yxat qaytaradi."""
    ulanish = sqlite3.connect(BAZA_NOMI)
    kursor = ulanish.cursor()
    kursor.execute(
        "SELECT id, fan, vazifa, muddat, bajarildi FROM vazifalar ORDER BY id DESC"
    )
    qatorlar = kursor.fetchall()
    ulanish.close()

    if not qatorlar:
        print("Hozircha vazifalar yo'q.")
        return []

    print("\n--- Uy vazifalari ro'yxati ---")
    for q in qatorlar:
        holat = "Bajarildi" if q[4] == 1 else "Bajarilmadi"
        muddat_matn = q[3] if q[3] else "Belgilanmagan"
        print(f"[{q[0]}] {q[1]} — {q[2]} (Muddat: {muddat_matn}) | {holat}")
    return qatorlar


def id_sorash(xabar: str) -> int | None:
    """Foydalanuvchidan butun son (ID) so'raydi, noto'g'ri kiritishda yiqilmaydi."""
    qiymat = input(xabar).strip()
    if not qiymat:
        print("Xato: Bo'sh qiymat kiritildi.")
        return None
    try:
        return int(qiymat)
    except ValueError:
        print("Xato: Iltimos, faqat raqam kiriting.")
        return None


def bajarildi_belgilash() -> None:
    """Tanlangan vazifani bajarilgan deb belgilaydi."""
    if not royxatni_korish():
        return
    vazifa_id = id_sorash("Bajarildi deb belgilash uchun vazifa ID sini kiriting: ")
    if vazifa_id is None:
        return

    ulanish = sqlite3.connect(BAZA_NOMI)
    kursor = ulanish.cursor()
    kursor.execute(
        "UPDATE vazifalar SET bajarildi = 1 WHERE id = ?",
        (vazifa_id,),
    )
    ulanish.commit()
    ozgargan = kursor.rowcount
    ulanish.close()

    if ozgargan == 0:
        print("Bunday ID li vazifa topilmadi.")
    else:
        print("Vazifa bajarildi deb belgilandi.")


def vazifa_ochirish() -> None:
    """Tanlangan vazifani bazadan o'chiradi."""
    if not royxatni_korish():
        return
    vazifa_id = id_sorash("O'chirish uchun vazifa ID sini kiriting: ")
    if vazifa_id is None:
        return

    ulanish = sqlite3.connect(BAZA_NOMI)
    kursor = ulanish.cursor()
    kursor.execute(
        "DELETE FROM vazifalar WHERE id = ?",
        (vazifa_id,),
    )
    ulanish.commit()
    ochirilgan = kursor.rowcount
    ulanish.close()

    if ochirilgan == 0:
        print("Bunday ID li vazifa topilmadi.")
    else:
        print("Vazifa o'chirildi.")


def menyu() -> None:
    """Asosiy while True menyu sikli."""
    baza_yaratish()
    while True:
        print("\n=== Uy Vazifalari Daftari ===")
        print("1. Vazifa qo'shish")
        print("2. Vazifalar ro'yxati")
        print("3. Bajarildi deb belgilash")
        print("4. Vazifani o'chirish")
        print("5. Chiqish")

        tanlov = input("Tanlovingizni kiriting (1-5): ").strip()
        if tanlov == "1":
            vazifa_qoshish()
        elif tanlov == "2":
            royxatni_korish()
        elif tanlov == "3":
            bajarildi_belgilash()
        elif tanlov == "4":
            vazifa_ochirish()
        elif tanlov == "5":
            print("Dasturdan chiqildi.")
            break
        else:
            print("Xato: 1 dan 5 gacha raqam kiriting.")


if __name__ == "__main__":
    menyu()
