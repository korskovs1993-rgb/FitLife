# Проект FitLife - MVP версия 1.0
user_name = input("Как тебя зовут? ")
user_age = int(input("Сколько тебе лет? "))
user_weight = float(input("Ваш вес (в кг): "))
user_height = float(input("Ваш рост (в метрах, например 1.75): "))
bmi = round(user_weight / (user_height ** 2), 1)
WATERBALANC = 30
CONVERT = 1000
water_ml = user_weight * WATERBALANC
water_l = round(water_ml / CONVERT, 1)
print(f"Привет {user_name}!")
print(f"Отчет для пользователя: {user_name} ({user_age}) г.")
print(f"Твой Индекс Массы Тела : {bmi}")
print(f"Рекомендуемая норма воды: {water_l}л. в день")
print("Расчет окончен. Будьте здоровы!")
