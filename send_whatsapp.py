from time import sleep
import pyperclip
import pandas as pd  # <--- добавили pandas для работы с Excel
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

EXCEL_FILE = "contacts.xlsx"  # имя Excel-файла

DELAY_BETWEEN_PERSONS = 3  # задержка между отправкой сообщений


PARENT_MESSAGE_TEMPLATE = """Добрый день! Добро пожаловать в IT-школу Codify 💙

Рады сообщить, что ваш ребенок {child_name} начинает обучение на курс "Создание сайтов HTML/CSS" 📚

📅 Старт: 10 февраля
🗓 Дни: Вторник, Четверг
🕓 Время: 14:30-16:30
📍 Адрес: БЦ "Асыл-Таш" (вход с улицы Гоголя, 6 этаж)

Чтобы вы всегда были в курсе расписания и важных обновлений, приглашаем вас в родительскую группу. Там будут расписание, напоминания, новости и короткие отчёты о занятиях:
👉 https://chat.whatsapp.com/F9vchSruo6t5fSuEAaen4a

Если появятся вопросы, обязательно пишите 🙌
"""

STUDENT_MESSAGE_TEMPLATE = """Добрый день, {student_name}! Добро пожаловать в IT-школу Codify 💙

Рады сообщить о старте курса "Создание сайтов HTML/CSS" 📚

📅 Старт: 10 февраля
🗓 Дни: Вторник, Четверг
🕓 Время: 9:30-11:30
📍 Адрес: БЦ "Асыл-Таш" (вход с улицы Гоголя, 6 этаж)

Просим присоединиться в группу для студентов, где вы сможете общаться с преподавателем и своими однокурсниками:
👉 https://t.me/+IAZNWXkg_rczMjhi 

Если появятся вопросы, обязательно пишите 🙌
"""


def load_contacts_from_excel(path: str):
    """
    Читаем родителей и студентов из Excel-файла.
    Ожидается:
    - лист 'parents' с колонками: phone, child_name
    - лист 'students' с колонками: phone, name
    """
    parents = []
    students = []

    try:
        parents_df = pd.read_excel(path, sheet_name="parents")
        students_df = pd.read_excel(path, sheet_name="students")
    except Exception as e:
        print(f"❌ Ошибка при чтении Excel-файла '{path}': {e}")
        return parents, students

    # Преобразуем DataFrame в список словарей
    for _, row in parents_df.iterrows():
        phone = str(row.get("phone", "")).strip()
        child_name = str(row.get("child_name", "")).strip()
        if phone and child_name:
            parents.append({"phone": phone, "child_name": child_name})

    for _, row in students_df.iterrows():
        phone = str(row.get("phone", "")).strip()
        name = str(row.get("name", "")).strip()
        if phone and name:
            students.append({"phone": phone, "name": name})

    return parents, students


def send_whatsapp_message(driver, phone: str, message: str, person_label: str) -> bool:
    """
    Отправляет ОДНО многострочное сообщение с эмодзи:
    - текст целиком кладём в буфер обмена
    - Ctrl+V для вставки
    - один Enter для отправки
    """
    print(f"\n📱 Открываем чат с {phone} ({person_label})...")

    try:
        driver.get(f"https://web.whatsapp.com/send?phone={phone}")
        sleep(5)

        input_box = WebDriverWait(driver, 20).until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "div[contenteditable='true'][data-tab='10']")
            )
        )

        pyperclip.copy(message)

        input_box.click()
        sleep(0.3)

        input_box.send_keys(Keys.CONTROL, "v")
        sleep(0.5)

        input_box.send_keys(Keys.ENTER)

        print("✅ Сообщение отправлено одним блоком (со смайликами)")
        return True

    except Exception as e:
        print(f"❌ Ошибка при отправке {phone}: {str(e)}")
        return False


def main():
    print("=== WhatsApp Welcome Sender ===")

    # Загружаем данные из Excel
    parents, students = load_contacts_from_excel(EXCEL_FILE)

    print(f"Родителей: {len(parents)} человек")
    print(f"Студентов: {len(students)} человек")
    print("-" * 40)

    driver = webdriver.Chrome()

    try:
        print("\n🌐 Открываем WhatsApp Web...")
        driver.get("https://web.whatsapp.com")

        print("📱 Пожалуйста, отсканируйте QR-код в течение 30 секунд...")
        sleep(30)

        try:
            WebDriverWait(driver, 30).until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "div[contenteditable='true']")
                )
            )
            print("✅ WhatsApp Web успешно загружен!")
        except Exception:
            print("⚠ Не удалось загрузить WhatsApp Web. Проверь подключение и авторизацию.")
            return

        stats = {
            "parents_sent": 0,
            "students_sent": 0,
            "parents_failed": 0,
            "students_failed": 0,
        }

        if parents:
            print(f"\n👨‍👩‍👧 ОТПРАВКА РОДИТЕЛЯМ ({len(parents)} человек)")
            for i, parent in enumerate(parents):
                phone = parent["phone"]
                child_name = parent["child_name"]

                message = PARENT_MESSAGE_TEMPLATE.format(child_name=child_name)

                print(f"\n[{i + 1}/{len(parents)}] Родитель ребёнка: {child_name} ({phone})")
                if send_whatsapp_message(driver, phone, message, f"родитель {child_name}"):
                    stats["parents_sent"] += 1
                else:
                    stats["parents_failed"] += 1

                if i < len(parents) - 1:
                    sleep(DELAY_BETWEEN_PERSONS)

        if students:
            print(f"\n🎓 ОТПРАВКА СТУДЕНТАМ ({len(students)} человек)")
            for i, student in enumerate(students):
                phone = student["phone"]
                name = student["name"]

                message = STUDENT_MESSAGE_TEMPLATE.format(student_name=name)

                print(f"\n[{i + 1}/{len(students)}] Студент: {name} ({phone})")
                if send_whatsapp_message(driver, phone, message, f"студент {name}"):
                    stats["students_sent"] += 1
                else:
                    stats["students_failed"] += 1

                if i < len(students) - 1:
                    sleep(DELAY_BETWEEN_PERSONS)

        print("\n" + "=" * 40)
        print("📊 СТАТИСТИКА ОТПРАВКИ:")
        print(f"Родителям: {stats['parents_sent']} успешно, {stats['parents_failed']} с ошибкой")
        print(f"Студентам: {stats['students_sent']} успешно, {stats['students_failed']} с ошибкой")
        print(f"Всего: {stats['parents_sent'] + stats['students_sent']} успешных отправок")
        print("=" * 40)

    finally:
        print("\nЗавершение работы через 5 секунд...")
        sleep(5)
        driver.quit()


if __name__ == "__main__":
    main()
