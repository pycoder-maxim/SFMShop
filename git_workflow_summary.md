# Git Workflow для проекта SFMShop

## Использованные команды Git

### Основные команды
- `git init` - инициализация репозитория
- `git status` - проверка состояния рабочего каталога
- `git add <file>` - добавление файлов в staging area
- `git commit -m "message"` - создание коммита с сообщением
- `git log --oneline` - просмотр истории коммитов в сокращенном формате
- `git log --stat` - просмотр статистики изменений по файлам

### Работа с ветками
- `git branch` - просмотр локальных веток
- `git branch <name>` - создание новой ветки
- `git checkout <name>` - переключение на ветку
- `git checkout -b <name>` - создание и переключение на новую ветку
- `git merge <branch>` - слияние ветки в текущую
- `git branch -a` - просмотр всех веток (включая удаленные)

### Удаленный репозиторий
- `git remote add origin <url>` - добавление удаленного репозитория
- `git push -u origin <branch>` - отправка ветки в удаленный репозиторий

### Анализ и сравнение
- `git log --oneline --graph --all` - визуализация истории всех веток
- `git diff <branch1> <branch2>` - сравнение веток
- `git show <commit_hash>` - просмотр конкретного коммита
- `git log --author="имя"` - фильтрация коммитов по автору

## Созданные ветки

### Основные ветки
- `main` - основная ветка проекта, содержит стабильную версию кода

### Feature-ветки
- `feature/add-discount-system` - система скидок (метод apply_discount)
- `feature/add-inventory-management` - управление складом (check_stock, update_stock)
- `feature/add-shipping` - расчет доставки (calculate_shipping)
- `feature/add-logging` - система логирования (logger.py)
- `feature/add-caching` - система кэширования (cache.py)
- `feature/add-discount` - модификация get_total_price со скидкой
- `feature/round-price` - модификация get_total_price с округлением
- `feature/inventory-management-v2` - альтернативная ветка для управления складом

## Разрешенные конфликты

### Конфликт 1: src/models/product.py (calculate_shipping vs get_category)
**Причина:** В ветке `feature/add-shipping` был добавлен метод `calculate_shipping()`, а в `main` - метод `get_category()` в том же файле.

**Разрешение:** Оба метода были сохранены, маркеры конфликта удалены. В результате в классе Product появились оба метода.

### Конфликт 2: src/models/product.py (get_total_price)
**Причина:** В ветке `feature/add-discount` метод был изменен для учета скидки (return self.price * self.quantity * 0.9), а в ветке `feature/round-price` - для округления результата (return round(self.price * self.quantity, 2)).

**Разрешение:** Оба изменения объединены: `return round(self.price * self.quantity * 0.9, 2)`

## Стратегия работы с ветками

### Модель ветвления
1. **main** - всегда стабильная версия, готовая к релизу
2. **feature/\*** - ветки для новых функций
3. Каждая новая функция разрабатывается в отдельной ветке

### Процесс работы
1. Создание feature-ветки от `main` (`git checkout -b feature/name`)
2. Разработка и коммиты в feature-ветке
3. Периодическое обновление из `main` (`git merge main`)
4. Создание Pull Request
5. Code Review и слияние в `main`

### Правила коммитов
- Сообщения коммитов должны быть осмысленными
- Использовать русский или английский язык (единообразие)
- Один коммит - одна логическая задача

## Выводы
Проект SFMShop использует Git для управления версиями с feature-ветками.
В процессе работы были успешно разрешены конфликты, что демонстрирует понимание workflow.
Рекомендуется продолжать использовать branch strategy с регулярными merge из main.
