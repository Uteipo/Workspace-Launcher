#  Workspace Launcher

Современный десктопный лаунчер сценариев для Windows, написанный на Python с использованием библиотеки **CustomTkinter**. Позволяет в один клик переключить компьютер в игровой режим, подготовить рабочее пространство для разработки или управлять питанием и автозапуском системы.

---
Workspace Launcher (Update) — улучшенная версия минималистичного лаунчера сценариев для Windows. Теперь с поддержкой горячих клавиш (Ctrl+V), надежной обработкой ошибок автозагрузки и возможностью создавать собственные карточки-сценарии. Сохраняет скорость, темный UI и простоту оригинала, но становится удобнее в использовании.


## Возможности

* Игровой режим** — мгновенно переключает схему электропитания Windows на *«Высокую производительность»* (`powercfg`) и автоматически запускает клиент Steam.
* Режим разработки** — открывает GitHub в браузере по умолчанию и запускает редактор кода **VS Code**.
* Выключение ПК** — быстрое завершение работы Windows в один клик с защитным окном подтверждения от случайного нажатия.
* Автозапуск с Windows** — встроенный переключатель, который безопасно добавляет или удаляет лаунчер из автозагрузки через реестр Windows (`HKEY_CURRENT_USER\...\Run`).

---

##  Стек технологий

* **Python 3**
* **CustomTkinter** — современный тёмный UI со скруглёнными карточками и плавным откликом
* **Стандартные библиотеки Windows / Python:** `subprocess`, `winreg`, `webbrowser`, `os`, `sys`
* **PyInstaller** — сборка в автономный `.exe`-файл

---

##Запуск из исходников

1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com
   cd Workspace-Launcher
   ```

2. Установите библиотеку `customtkinter`:
   ```bash
   pip install customtkinter
   ```

3. Запустите приложение:
   ```bash
   python "Workspace Launcher.py"
   ```

---
Сборка в `.exe`

Для компиляции в один исполняемый файл без консоли с сохранением всех тем оформления используйте команду:

```bash
pyinstaller --noconsole --onefile --collect-all customtkinter "Workspace Launcher.py"
```

Готовый файл появится в папке `dist/`.

# Workspace-Launcher
Modern Windows scenario launcher built with Python &amp; CustomTkinter. Switch to High Performance gaming mode, launch dev tools, or manage Windows startup in one click.



