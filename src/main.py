# ==================
# УРОК 1: ПЕРЕМЕННЫЕ И СТРОКИ (STR)
# ==================

# Решение задачи от тимлида
company_name = "SFMShop"

welcome_message = "Добро пожаловать в " + company_name + "!"
slogan = company_name + " - лучший выбор для покупок"
email_subject = "Спасибо за покупку в " + company_name

print(welcome_message)
print(slogan)
print(email_subject)

# Практика: Задание 1 - Форматирование имен пользователей
raw_name_1 = "ИВАН"
raw_name_2 = "мария"
raw_name_3 = "пЕТР"

formatted_name_1 = raw_name_1.capitalize()
formatted_name_2 = raw_name_2.capitalize()
formatted_name_3 = raw_name_3.capitalize()

print(formatted_name_1)
print(formatted_name_2)
print(formatted_name_3)

# Практика: Задание 2 - Форматирование цены
price = "1999"

price_prefix = "от"
currency = "руб."

formatted_price = price_prefix + " " + price + " " + currency
print(formatted_price)

# Практика: Задание 3 - Расширенная обработка имен
name_1 = "  ИВАН  "
name_2 = "мария"
name_3 = "  пЕТР  "
name_4 = "АННА"
name_5 = "  олег  "

cleaned_name_1 = name_1.strip().capitalize()
cleaned_name_2 = name_2.strip().capitalize()
cleaned_name_3 = name_3.strip().capitalize()
cleaned_name_4 = name_4.strip().capitalize()
cleaned_name_5 = name_5.strip().capitalize()

print(cleaned_name_1)
print(cleaned_name_2)
print(cleaned_name_3)
print(cleaned_name_4)
print(cleaned_name_5)
