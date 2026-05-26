# git_help.py - интерактивный справочник по Git
commands = {
    "1": {
        "name": "git init",
        "desc": "Инициализирует новый Git-репозиторий в текущей папке.",
        "example": "git init"
    },
    "2": {
        "name": "git clone <url>",
        "desc": "Клонирует удалённый репозиторий на локальный компьютер.",
        "example": "git clone https://github.com/username/repo.git"
    },
    "3": {
        "name": "git add <файл>",
        "desc": "Добавляет файл в staging area (подготовку к коммиту).",
        "example": "git add README.md"
    },
    "4": {
        "name": "git add .",
        "desc": "Добавляет все изменённые файлы в staging area.",
        "example": "git add ."
    },
    "5": {
        "name": "git commit -m 'сообщение'",
        "desc": "Фиксирует изменения в репозитории с сообщением.",
        "example": "git commit -m 'Добавлен файл README'"
    },
    "6": {
        "name": "git status",
        "desc": "Показывает состояние рабочего каталога и staging area.",
        "example": "git status"
    },
    "7": {
        "name": "git log",
        "desc": "Показывает историю коммитов.",
        "example": "git log --oneline"
    },
    "8": {
        "name": "git branch",
        "desc": "Показывает список веток.",
        "example": "git branch"
    },
    "9": {
        "name": "git branch <имя>",
        "desc": "Создаёт новую ветку.",
        "example": "git branch feature-login"
    },
    "10": {
        "name": "git checkout <ветка>",
        "desc": "Переключается на другую ветку.",
        "example": "git checkout feature-login"
    },
    "11": {
        "name": "git checkout -b <ветка>",
        "desc": "Создаёт и переключается на новую ветку.",
        "example": "git checkout -b bugfix"
    },
    "12": {
        "name": "git merge <ветка>",
        "desc": "Сливает указанную ветку в текущую.",
        "example": "git merge feature-login"
    },
    "13": {
        "name": "git push origin <ветка>",
        "desc": "Отправляет коммиты в удалённый репозиторий.",
        "example": "git push origin main"
    },
    "14": {
        "name": "git pull origin <ветка>",
        "desc": "Забирает изменения из удалённого репозитория и сливает их.",
        "example": "git pull origin main"
    },
    "15": {
        "name": "git remote -v",
        "desc": "Показывает список удалённых репозиториев.",
        "example": "git remote -v"
    },
    "16": {
        "name": "git remote add origin <url>",
        "desc": "Добавляет удалённый репозиторий с именем origin.",
        "example": "git remote add origin https://github.com/user/repo.git"
    },
    "17": {
        "name": "git diff",
        "desc": "Показывает различия между файлами.",
        "example": "git diff"
    },
    "18": {
        "name": "git reset --hard <commit>",
        "desc": "Откатывает до указанного коммита (опасно!).",
        "example": "git reset --hard HEAD~1"
    },
    "19": {
        "name": "git stash",
        "desc": "Временно прячет незакоммиченные изменения.",
        "example": "git stash"
    },
    "20": {
        "name": "git stash pop",
        "desc": "Восстанавливает спрятанные изменения.",
        "example": "git stash pop"
    }
}

def show_workflow():
    print("\n" + "=" * 60)
    print("ТИПОВОЙ РАБОЧИЙ ПРОЦЕСС Git + GitHub")
    print("=" * 60)
    print("""
1. Создать репозиторий на GitHub (кнопка New)
2. Скопировать URL (например, https://github.com/user/newrepo.git)
3. git clone https://github.com/user/newrepo.git
4. cd newrepo
5. Создать/изменить файлы
6. git add .
7. git commit -m "Первый коммит"
8. git push origin main
9. Для работы над новой функцией:
   git checkout -b feature-1
   ... внести изменения ...
   git add .
   git commit -m "Добавлена новая функция"
   git push origin feature-1
10. На GitHub создать Pull Request и влить в main
11. На локальной машине: git checkout main && git pull
    """)


def main():
    print("=" * 60)
    print("СИСТЕМА КОНТРОЛЯ ВЕРСИЙ GIT")
    print("Справочник команд и примеров использования")
    print("=" * 60)

    while True:
        print("\nВыберите действие:")
        print("1 - Показать все команды")
        print("2 - Показать подробно одну команду")
        print("3 - Показать типовой рабочий процесс")
        print("0 - Выход")
        choice = input("Ваш выбор: ").strip()

        if choice == "0":
            print("До свидания!")
            break
        elif choice == "1":
            print("\n" + "-" * 40)
            for key, cmd in commands.items():
                print(f"{key}. {cmd['name']}")
            print("-" * 40)
        elif choice == "2":
            print("\nВведите номер команды (1–20):")
            for key, cmd in commands.items():
                print(f"{key}. {cmd['name']}")
            cmd_num = input("Номер: ").strip()
            if cmd_num in commands:
                c = commands[cmd_num]
                print("\n" + "-" * 40)
                print(f"Команда: {c['name']}")
                print(f"Описание: {c['desc']}")
                print(f"Пример:   {c['example']}")
                print("-" * 40)
            else:
                print("Неверный номер команды.")
        elif choice == "3":
            show_workflow()
        else:
            print("Неверный выбор. Введите 1, 2, 3 или 0.")

if __name__ == "__main__":
    main()