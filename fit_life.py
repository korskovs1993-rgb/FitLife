# Проект FitLife - MVP версия 1.0
user_name = input("Как тебя зовут? ")
user_age = int(input("Сколько тебе лет? "))
user_weight = float(input("Ваш вес (в кг): "))
while True:
    try:
        user_height = float(input("Ваш рост (в метрах, например 1.75): "))
        break
    except ValueError:
        print("Ошибка! Введите Ваш рост в метрах (в формате 1.75м): ")
# расчёт индекса массы тела
bmi = round(user_weight / (user_height ** 2), 1)
WATER_BALANC = 30
CONVERT = 1000
# расчёт нормы воды
water_ml = user_weight * WATER_BALANC
# перевод в литры
water_l = round(water_ml / CONVERT, 1)
print(f"Привет {user_name}!")
print(f"Отчет для пользователя: {user_name} ({user_age}) г.")
print(f"Твой Индекс Массы Тела : {bmi}")
print(f"Рекомендуемая норма воды: {water_l}л. в день")
print("Расчет окончен. Будьте здоровы!")

# в прошлый раз не отправлялась работа с исправлениями. слетела
# винда, пришлось всё настраивать заного. вместо того, чтобы клонировать
# репозиторий, я его просто скачал. по этому правки не отправлялись.
# сейчас вроде разобрался
