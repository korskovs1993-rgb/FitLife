# Проект FitLife - MVP версия 1.0
WATER_PER_KG = 30
CONVERT_TO_L = 1000
user_name = input("Как тебя зовут? ")
while True:
    try:
        user_age = int(input("Сколько тебе лет? "))
        break
    except ValueError:
        print("Ошибка! Введите Ваш возраст в виде числа: ")
while True:        
    try:
        user_weight = float(input("Ваш вес (в кг): "))
        break
    except ValueError:
        print("Ошибка! Введите Ваш вес в виде числа: ")
while True:       
    try:
        user_height = float(input("Ваш рост (в метрах, например 1.75): "))
        break
    except ValueError:
        print("Ошибка! Введите Ваш рост в метрах (в формате 1.75м): ")
# расчёт индекса массы тела
bmi = round(user_weight / (user_height ** 2), 1)
# расчёт нормы воды
water_ml = user_weight * WATER_PER_KG
# перевод в литры
water_l = round(water_ml / CONVERT_TO_L, 1)
print(f"Привет {user_name}!")
print(f"Отчет для пользователя: {user_name} ({user_age}) г.")
print(f"Твой Индекс Массы Тела : {bmi}")
print(f"Рекомендуемая норма воды: {water_l}л. в день")
print("Расчет окончен. Будьте здоровы!")
