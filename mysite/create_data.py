import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')

import django
django.setup()

from bboard.models import Rubric, Bb

import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')

import django

django.setup()

from bboard.models import Rubric, Bb

# Создаем рубрики
rubrics = ['Транспорт', 'Недвижимость', 'Электроника', 'Мебель', 'Одежда']
for name in rubrics:
    Rubric.objects.get_or_create(name=name)

# Создаем объявления с РАЗНЫМИ рубриками
ads = [
    ('Продам ноутбук HP', 'Ноутбук в отличном состоянии', 25000, 'Электроника'),
    ('Сдам квартиру', '2-комнатная в центре, ремонт', 30000, 'Недвижимость'),
    ('Продам iPhone 12', '128GB, черный, гарантия', 45000, 'Электроника'),
    ('Куплю диван', 'Новый или б/у, угловой', 15000, 'Мебель'),
    ('Продам автомобиль Toyota', '2018 год, пробег 50к км', 800000, 'Транспорт'),
    ('Продам куртку', 'Кожаная, размер L', 5000, 'Одежда'),
]

for title, content, price, rubric_name in ads:
    # Находим рубрику по имени
    rubric = Rubric.objects.get(name=rubric_name)

    Bb.objects.create(
        title=title,
        content=content,
        price=price,
        rubric=rubric  # Используем РАЗНЫЕ рубрики
    )

print(f"✅ Создано {Rubric.objects.count()} рубрик")
print(f"✅ Создано {Bb.objects.count()} объявлений")