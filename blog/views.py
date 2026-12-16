
SALON = {
    'name': 'Aura Beauty',
    'slogan': 'Забота о коже, которая заметна',
    'phone': '+7 700 000 00 00',
    'address': 'г. Астана, ул. Достык 10, кабинет 5',
    'hours': 'Пн–Сб: 10:00–20:00',
}

SERVICES = [
    {'id': 1, 'title': 'Чистка лица', 'short': 'Глубокое очищение пор',
     'description': 'Комбинированная чистка: ультразвук и ручное очищение.',
     'price': 12000, 'duration': 60,
     'steps': ['Демакияж', 'Распаривание', 'Чистка', 'Успокаивающая маска']},
    {'id': 2, 'title': 'Пилинг', 'short': 'Мягкое обновление кожи',
     'description': 'Поверхностный пилинг выравнивает тон кожи.',
     'price': 9000, 'duration': 45,
     'steps': ['Диагностика кожи', 'Нанесение пилинга', 'Нейтрализация', 'Крем']},
    {'id': 3, 'title': 'Мезотерапия', 'short': 'Витаминные коктейли для кожи',
     'description': 'Микроинъекции с витаминами и гиалуроновой кислотой.',
     'price': 25000, 'duration': 60,
     'steps': ['Консультация', 'Обработка кожи', 'Микроинъекции', 'Маска']},
    {'id': 4, 'title': 'Биоревитализация', 'short': 'Глубокое увлажнение изнутри',
     'description': 'Препараты с гиалуроновой кислотой возвращают коже упругость.',
     'price': 45000, 'duration': 60,
     'steps': ['Консультация', 'Анестезия', 'Введение препарата', 'Рекомендации']},
    {'id': 5, 'title': 'Массаж лица', 'short': 'Лифтинг и расслабление мышц',
     'description': 'Скульптурный массаж улучшает овал лица.',
     'price': 8000, 'duration': 50,
     'steps': ['Очищение', 'Масло', 'Массаж по линиям', 'Крем']},
    {'id': 6, 'title': 'Альгинатная маска', 'short': 'Освежает и успокаивает кожу',
     'description': 'Охлаждающая маска снимает покраснения.',
     'price': 6000, 'duration': 40,
     'steps': ['Очищение', 'Сыворотка', 'Маска', 'Крем']},
]

MASTER = {
    'name': 'Балжан',
    'role': 'Косметолог-эстетист',
    'bio': 'Помогаю коже выглядеть здоровой без лишних процедур.',
    'facts': ['5 лет опыта', 'Более 1200 клиентов', '15 сертификатов'],
    'diplomas': ['Медицинский колледж, косметология', 'Курс по инъекционным методикам'],
}

REVIEWS = [
    {'name': 'Аружан', 'rating': 5, 'service': 'Чистка лица', 'text': 'Кожа стала гладкой, ничего не болело.'},
    {'name': 'Мадина', 'rating': 5, 'service': 'Мезотерапия', 'text': 'Прошла курс, лицо выглядит свежее.'},
    {'name': 'Дина', 'rating': 4, 'service': 'Пилинг', 'text': 'Хороший результат, немного шелушилась кожа.'},
]

GALLERY = [
    {'title': 'Чистка лица', 'color': '#f6d5dc'},
    {'title': 'Пилинг', 'color': '#fde8d7'},
    {'title': 'Мезотерапия', 'color': '#e5d8f0'},
    {'title': 'Биоревитализация', 'color': '#d6ecf3'},
    {'title': 'Массаж лица', 'color': '#dcefd9'},
    {'title': 'Наш кабинет', 'color': '#f3e3d3'},
]

PROFILE = {
    'name': 'Айгерим К.',
    'phone': '+7 701 000 00 00',
    'email': 'aigerim@example.com',
    'bonus': 2400,
    'appointments': [
        {'date': '24 ноября, 15:00', 'service': 'Чистка лица', 'status': 'Подтверждено'},
        {'date': '8 декабря, 12:30', 'service': 'Альгинатная маска', 'status': 'Ожидает'},
    ],
    'history': [
        {'date': '2 октября', 'service': 'Пилинг', 'price': 9000},
        {'date': '14 сентября', 'service': 'Массаж лица', 'price': 8000},
    ],
}
from django.shortcuts import render

# Create your views here.
# views.py
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello World")

def mane (request):
    flag = request.GET.get('flag')
    try:
        if bool(flag) == True:
            return HttpResponse ("Привет! Это главная страница")
        else:
            return HttpResponse ("У Вас неправильный флаг")    
    except:
        return HttpResponse ("У Вас нет доступа")
                
    
    

def about (request):

    age = request.GET.get('age')

    if age is None:
        return HttpResponse("Вы не указали возраст")

    age = int(age)

    if age >= 18:
        return HttpResponse("Вы совершеннолетний")
    else:
        return HttpResponse("Вы несовершеннолетний")    

def price (request):
    count = request.GET.get('count')
    
    if count is None:
        return HttpResponse ("Вы не указали количества товара")

    count = int(count)

    if count>100:
        return HttpResponse("На складе нет такого количества товара")
    else:
        return HttpResponse("На складе есть такое количества товара")     

    

def support (request):
    message= request.GET.get('message')
    
    
    if message is None:
        return HttpResponse ("Ждем Вашего сообщения")
    
    #message = len (message)
    try:
        if message>10:
            return HttpResponse ("Слишком длинное сообщение")
        if message==0:
            return HttpResponse ("Нет сообщения")    
        else:
            return HttpResponse ("С Вами свяжется менеджер")     
    except:
        return HttpResponse("Ошибка")

def calc(request):
    #return HttpResponse("Это страница калькулятора")
    try:
        a = request.GET.get('a1')
        b = request.GET.get('b1')
        c = request.GET.get('c1') 
        print(a,b,c)
        if a is None:
            return HttpResponse ("Нет параметра 'a'")
        if b is None:
            return HttpResponse ("Нет параметра 'b'")
        if c is None:
            return HttpResponse ("Нет параметра 'c'")        
        if str(c)=="plus":
            print("Плюс сработало")
            return HttpResponse (int(a)+int(b))
        elif str(c)=="minuse":
            return HttpResponse (int(a)-int(b))
    except:
        return HttpResponse ("Ошибка")        



def summ(a,b):
    return a+b    
def temp(a,b):
    return 
    

def gallery(request):
    return render(request, 'gallery.html') 

def index(request):
    return render(request, 'index.html', SERVICES[:3])

def about(request):
    return render(request, 'about.html')

def reviews (request):
    return render(request, 'reviews.html')

def profile(request):
    return render(request, 'profile.html') 

def prices(request):
    return render(request, 'prices.html')

def service(request):
    return render(request, 'service.html')

def services(request):
    return render(request, 'services.html')

def contacts(request):
    return render(request, 'contacts.html')  

def login(request):
    return render(request, 'login.html') 


    

    
