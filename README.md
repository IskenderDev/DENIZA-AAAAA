WhatsApp Welcome Sender 📲

Скрипт автоматически отправляет приветственные сообщения родителям и студентам через WhatsApp Web, беря контакты из Excel-файла.

1. Требования

💻 Windows 10/11

🐍 Python 3.10+ установлен и добавлен в PATH

🌐 Установлен Google Chrome

📦 Библиотеки Python:

selenium

pyperclip

pandas

openpyxl

2. Клонирование / подготовка проекта

Скопируй файлы в отдельную папку, например:

C:\Users\isken\Desktop\Deniza-aaa


Внутри должны быть:

send_whatsapp.py — основной скрипт

contacts.xlsx — файл с контактами (см. ниже)

(опционально) README.md — этот файл

3. Создание и активация виртуального окружения

Открой PowerShell в папке проекта:

cd C:\Users\isken\Desktop\Deniza-aaa

3.1. Создать виртуальное окружение
python -m venv .venv

3.2. Активировать окружение
.\.venv\Scripts\activate


В начале строки должно появиться:

(.venv) PS C:\Users\isken\Desktop\Deniza-aaa>

4. Установка зависимостей

В активированном .venv выполни:

pip install --upgrade pip
pip install selenium pyperclip pandas openpyxl


Проверить, что всё установилось:

pip list


Ищи в списке: selenium, pyperclip, pandas, openpyxl.

5. Настройка Excel-файла contacts.xlsx

В корне проекта (там же, где send_whatsapp.py) должен лежать файл:

contacts.xlsx


Структура файла:

5.1. Лист parents (родители)

Имя листа: parents

phone	child_name
996556566299	Айдар Джумашов
996700000001	Алина Садыкова

phone — номер в формате без плюса, только цифры, с кодом страны (например, 996...).

child_name — ФИО ребёнка.

5.2. Лист students (студенты)

Имя листа: students

phone	name
996770431430	Абдулла
996700000002	Малика

phone — номер студента в таком же формате.

name — имя студента.

⚠ Важно:

Названия листов — строго parents и students.

Названия колонок — строго phone, child_name, name.

Для колонки phone в Excel желательно поставить формат "Текст", чтобы не отрезались нули и не было экспоненты.

6. Запуск скрипта

В активированном окружении:

(.venv) PS C:\Users\isken\Desktop\Deniza-aaa> python send_whatsapp.py


Скрипт:

Откроет окно Chrome с https://web.whatsapp.com.

Попросит отсканировать QR-код с телефона.

После успешного входа начнёт по очереди:

Открывать чаты по номерам из Excel.

Вставлять подготовленный текст (через буфер обмена).

Отправлять одно многострочное сообщение целиком.

В консоли будет видно прогресс и статистику отправки.

7. Типичные ошибки и решения
7.1. No module named 'pyperclip' / pandas / selenium

Значит библиотека не установлена в текущем .venv.

Решение:

.\.venv\Scripts\activate
pip install pyperclip pandas openpyxl selenium

7.2. No such file or directory: 'contacts.xlsx'

Скрипт не нашёл Excel-файл.

Проверь:

Файл лежит в одной папке с send_whatsapp.py.

Имя файла точно contacts.xlsx (без .xls, без лишних _example).

Если хочешь, можно прописать полный путь в коде:

EXCEL_FILE = r"C:\Users\isken\Desktop\Deniza-aaa\contacts.xlsx"

7.3. Ошибка ChromeDriver only supports Chrome version ...

Если вдруг снова появится сообщение про несовместимую версию chromedriver:

Удали старый chromedriver.exe (например, D:\chromedriver\chromedriver.exe).

Убедись, что в PATH нет лишних путей к старому chromedriver.

Обнови selenium:

pip install -U selenium


Современный Selenium умеет сам подтягивать драйвер под твою версию Chrome.

8. Полезные заметки

Скрипт использует буфер обмена через pyperclip. Если у тебя в этот момент в буфере был другой текст — он перезапишется.

Между отправками есть пауза (DELAY_BETWEEN_PERSONS), чтобы не спамить слишком быстро.

Тексты сообщений можно менять прямо в переменных:

PARENT_MESSAGE_TEMPLATE

STUDENT_MESSAGE_TEMPLATE