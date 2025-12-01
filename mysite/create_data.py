import os
import django
import random

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from board.models import Rubric, Bb

print("Создаем тестовые данные...")

# Создаем рубрики
rubrics = ['Транспорт', 'Недвижимость', 'Электроника', 'Мебель', 'Одежда']
for name in rubrics:
    Rubric.objects.get_or_create(name=name)

print(f"✅ Создано рубрик: {Rubric.objects.count()}")

# Создаем объявления
ads = [
    ('Продам ноутбук HP', 'Ноутбук в отличном состоянии', 25000),
    ('Сдам 2-комнатную квартиру', 'В центре города', 30000),
    ('Продам iPhone 12', '128GB, черный', 45000),
    ('Куплю диван', 'Новый или б/у', 15000),
    ('Продам автомобиль Toyota', 'Camry 2018', 1200000),
    ('Сдам гараж', 'Отапливаемый', 5000),
]

for title, content, price in ads:
    Bb.objects.create(
        title=title,
        content=content,
        price=price,
        rubric=Rubric.objects.order_by('?').first()
    )

print(f"✅ Создано объявлений: {Bb.objects.count()}")
print("\nГотово! Запустите сервер: python manage.py runserver")