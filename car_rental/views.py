from django.shortcuts import render
from .models import Car, CarDealer, Customer, Order, Location

TRANSLATIONS = {
    "en": {
        "brand": "Velocity Fleet",
        "home": "Home",
        "cars": "Cars",
        "dealers": "Dealers",
        "locations": "Locations",
        "rentals": "Rentals",
        "contact": "Contact",
        "signin": "Sign In",
        "register": "Register",

        "hero_title_1": "Smart Car Rental",
        "hero_title_2": "Management",
        "hero_title_3": "for Dealerships",
        "hero_desc": "Manage cars, dealers, customers, and rental orders in one modern platform.",
        "browse_cars": "Browse Cars",
        "view_dashboard": "View Dashboard",

        "features_title": "System Features",
        "features_desc": "Core modules connected directly to your database models.",

        "feature1_title": "Vehicle Management",
        "feature1_desc": "Manage car inventory, availability, rent price, and location.",

        "feature2_title": "Dealership Profiles",
        "feature2_desc": "Track each dealership, earnings, contact information, and city.",

        "feature3_title": "Customer Records",
        "feature3_desc": "Store customer phone numbers, profile data, and rental history.",

        "feature4_title": "Rental Orders",
        "feature4_desc": "Create and manage orders linked to customer, dealer, and car.",

        "stats_cars": "Cars",
        "stats_customers": "Customers",
        "stats_dealers": "Dealers",
        "stats_orders": "Orders",

        "how_title": "How the System Works",
        "step1": "Add Dealers",
        "step1_desc": "Create dealership accounts and assign locations.",
        "step2": "Upload Cars",
        "step2_desc": "Add available cars with image, seats, and rent price.",
        "step3": "Register Customers",
        "step3_desc": "Save customer profiles and phone numbers.",
        "step4": "Create Orders",
        "step4_desc": "Rent cars and track rental status.",

        "fleet_title": "Available Cars",
        "fleet_desc": "Cars loaded directly from your Django database.",
        "view_inventory": "View Full Inventory",
        "details": "Details",
        "rent_now": "Rent Now",
        "sold_out": "Not Available",
        "available": "Available",
        "not_available": "Not Available",
        "seats": "Seats",

        "dealers_title": "Dealership Network",
        "earnings": "Total Earnings",
        "phone": "Phone",

        "dashboard_title": "Management Dashboard",
        "dashboard_desc": "A centralized interface for monitoring cars, customers, dealers, and rental activity.",
        "instant_orders": "Instant Order Processing",
        "damage_reports": "Rental Status Tracking",
        "forecasting": "Dealer Revenue Monitoring",

        "recent_activity": "Recent Activity",
        "fleet_utilization": "Fleet Utilization",
        "weekly_growth": "Weekly Growth",
        "car_model": "Car Model",
        "status": "Status",
        "revenue": "Revenue",
        "active": "Active",
        "pending": "Pending",

        "cta_title": "Start Managing Your Car Rental Business Smarter",
        "cta_desc": "A diploma-ready platform for managing automobile rental operations in a dealership system.",
        "register_now": "Register Now",
        "schedule_demo": "Schedule Demo",

        "footer_desc": "Automobile rental accounting system for dealership-based rental management.",
        "solutions": "Solutions",
        "company": "Company",
        "newsletter": "Newsletter",
        "fleet_tracking": "Fleet Tracking",
        "dealer_portal": "Dealer Portal",
        "revenue_analytics": "Revenue Analytics",
        "automated_billing": "Automated Billing",
        "about": "About Project",
        "partners": "Partners",
        "support": "Support",
        "privacy": "Privacy Policy",
        "newsletter_desc": "Get project updates and new features.",
        "email_placeholder": "Email address",
        "copyright": "© 2026 Velocity Fleet. Diploma Project."
    },

    "ru": {
        "brand": "Velocity Fleet",
        "home": "Главная",
        "cars": "Автомобили",
        "dealers": "Дилеры",
        "locations": "Локации",
        "rentals": "Аренда",
        "contact": "Контакты",
        "signin": "Войти",
        "register": "Регистрация",

        "hero_title_1": "Учет проката",
        "hero_title_2": "автомобилей",
        "hero_title_3": "в автосалоне",
        "hero_desc": "Управляйте автомобилями, дилерами, клиентами и заказами аренды в одной современной системе.",
        "browse_cars": "Смотреть авто",
        "view_dashboard": "Открыть панель",

        "features_title": "Возможности системы",
        "features_desc": "Основные модули напрямую связаны с вашей базой данных.",

        "feature1_title": "Управление автомобилями",
        "feature1_desc": "Учет автопарка, доступности, стоимости аренды и местоположения.",

        "feature2_title": "Профили дилеров",
        "feature2_desc": "Учет дилеров, доходов, контактных данных и города.",

        "feature3_title": "База клиентов",
        "feature3_desc": "Хранение телефонов клиентов, профилей и истории аренды.",

        "feature4_title": "Заказы аренды",
        "feature4_desc": "Создание и управление заказами, связанными с клиентом, дилером и автомобилем.",

        "stats_cars": "Автомобили",
        "stats_customers": "Клиенты",
        "stats_dealers": "Дилеры",
        "stats_orders": "Заказы",

        "how_title": "Как работает система",
        "step1": "Добавить дилеров",
        "step1_desc": "Создайте аккаунты дилеров и назначьте локации.",
        "step2": "Добавить автомобили",
        "step2_desc": "Загрузите автомобили с фото, количеством мест и ценой аренды.",
        "step3": "Зарегистрировать клиентов",
        "step3_desc": "Сохраните профили клиентов и номера телефонов.",
        "step4": "Создать заказы",
        "step4_desc": "Оформляйте аренду и отслеживайте статус заказа.",

        "fleet_title": "Доступные автомобили",
        "fleet_desc": "Автомобили загружаются напрямую из базы данных Django.",
        "view_inventory": "Весь автопарк",
        "details": "Подробнее",
        "rent_now": "Арендовать",
        "sold_out": "Недоступно",
        "available": "Доступен",
        "not_available": "Недоступен",
        "seats": "мест",

        "dealers_title": "Сеть дилеров",
        "earnings": "Общий доход",
        "phone": "Телефон",

        "dashboard_title": "Панель управления",
        "dashboard_desc": "Единый интерфейс для мониторинга автомобилей, клиентов, дилеров и заказов аренды.",
        "instant_orders": "Мгновенная обработка заказов",
        "damage_reports": "Отслеживание статуса аренды",
        "forecasting": "Контроль доходов дилеров",

        "recent_activity": "Последняя активность",
        "fleet_utilization": "Загрузка автопарка",
        "weekly_growth": "Недельный рост",
        "car_model": "Модель авто",
        "status": "Статус",
        "revenue": "Доход",
        "active": "Активен",
        "pending": "В ожидании",

        "cta_title": "Начните управлять прокатом автомобилей эффективнее",
        "cta_desc": "Готовая дипломная система для учета аренды автомобилей в автосалоне.",
        "register_now": "Зарегистрироваться",
        "schedule_demo": "Демо",

        "footer_desc": "Система учета проката автомобилей для управления арендой в автосалоне.",
        "solutions": "Решения",
        "company": "Компания",
        "newsletter": "Новости",
        "fleet_tracking": "Учет автопарка",
        "dealer_portal": "Панель дилера",
        "revenue_analytics": "Аналитика доходов",
        "automated_billing": "Автоматизация учета",
        "about": "О проекте",
        "partners": "Партнеры",
        "support": "Поддержка",
        "privacy": "Политика конфиденциальности",
        "newsletter_desc": "Получайте обновления проекта и новые функции.",
        "email_placeholder": "Email адрес",
        "copyright": "© 2026 Velocity Fleet. Дипломный проект."
    },

    "kk": {
        "brand": "Velocity Fleet",
        "home": "Басты бет",
        "cars": "Көліктер",
        "dealers": "Дилерлер",
        "locations": "Орналасулар",
        "rentals": "Жалдау",
        "contact": "Байланыс",
        "signin": "Кіру",
        "register": "Тіркелу",

        "hero_title_1": "Автокөлік жалдау",
        "hero_title_2": "есебі",
        "hero_title_3": "автосалон жүйесінде",
        "hero_desc": "Көліктерді, дилерлерді, клиенттерді және жалдау тапсырыстарын бір заманауи жүйеде басқарыңыз.",
        "browse_cars": "Көліктерді көру",
        "view_dashboard": "Басқару панелі",

        "features_title": "Жүйе мүмкіндіктері",
        "features_desc": "Негізгі модульдер сіздің дерекқорыңызбен тікелей байланысқан.",

        "feature1_title": "Көліктерді басқару",
        "feature1_desc": "Автопарк, қолжетімділік, жалдау бағасы және орналасу есебі.",

        "feature2_title": "Дилер профилдері",
        "feature2_desc": "Дилерлерді, табысты, байланыс деректерін және қаланы есепке алу.",

        "feature3_title": "Клиенттер базасы",
        "feature3_desc": "Клиенттердің телефондарын, профилдерін және жалдау тарихын сақтау.",

        "feature4_title": "Жалдау тапсырыстары",
        "feature4_desc": "Клиентке, дилерге және көлікке байланысқан тапсырыстарды құру және басқару.",

        "stats_cars": "Көліктер",
        "stats_customers": "Клиенттер",
        "stats_dealers": "Дилерлер",
        "stats_orders": "Тапсырыстар",

        "how_title": "Жүйе қалай жұмыс істейді",
        "step1": "Дилер қосу",
        "step1_desc": "Дилер аккаунттарын құрып, орналасуын бекітіңіз.",
        "step2": "Көлік қосу",
        "step2_desc": "Фото, орын саны және жалдау бағасымен көліктерді енгізіңіз.",
        "step3": "Клиент тіркеу",
        "step3_desc": "Клиент профилдері мен телефон нөмірлерін сақтаңыз.",
        "step4": "Тапсырыс құру",
        "step4_desc": "Жалдауды рәсімдеп, тапсырыс күйін бақылаңыз.",

        "fleet_title": "Қолжетімді көліктер",
        "fleet_desc": "Көліктер Django дерекқорынан тікелей жүктеледі.",
        "view_inventory": "Барлық автопарк",
        "details": "Толығырақ",
        "rent_now": "Жалдау",
        "sold_out": "Қолжетімсіз",
        "available": "Қолжетімді",
        "not_available": "Қолжетімсіз",
        "seats": "орын",

        "dealers_title": "Дилерлер желісі",
        "earnings": "Жалпы табыс",
        "phone": "Телефон",

        "dashboard_title": "Басқару панелі",
        "dashboard_desc": "Көліктерді, клиенттерді, дилерлерді және жалдау белсенділігін бақылауға арналған бірыңғай интерфейс.",
        "instant_orders": "Тапсырысты жедел өңдеу",
        "damage_reports": "Жалдау күйін бақылау",
        "forecasting": "Дилер табысын бақылау",

        "recent_activity": "Соңғы белсенділік",
        "fleet_utilization": "Автопарк жүктемесі",
        "weekly_growth": "Апталық өсім",
        "car_model": "Көлік моделі",
        "status": "Күйі",
        "revenue": "Табыс",
        "active": "Белсенді",
        "pending": "Күтуде",

        "cta_title": "Көлік жалдау бизнесін тиімдірек басқарыңыз",
        "cta_desc": "Автосалондағы автокөлік жалдау есебіне арналған дайын дипломдық жүйе.",
        "register_now": "Тіркелу",
        "schedule_demo": "Демо",

        "footer_desc": "Автосалондағы автокөлік жалдау есебін жүргізуге арналған жүйе.",
        "solutions": "Шешімдер",
        "company": "Компания",
        "newsletter": "Жаңалықтар",
        "fleet_tracking": "Автопарк есебі",
        "dealer_portal": "Дилер панелі",
        "revenue_analytics": "Табыс аналитикасы",
        "automated_billing": "Автоматтандырылған есеп",
        "about": "Жоба туралы",
        "partners": "Серіктестер",
        "support": "Қолдау",
        "privacy": "Құпиялылық саясаты",
        "newsletter_desc": "Жоба жаңартулары мен жаңа мүмкіндіктерді алыңыз.",
        "email_placeholder": "Email мекенжайы",
        "copyright": "© 2026 Velocity Fleet. Дипломдық жоба."
    }
}


def home(request):
    lang = request.GET.get("lang", "ru")
    if lang not in TRANSLATIONS:
        lang = "ru"

    t = TRANSLATIONS[lang]

    cars = Car.objects.select_related("location", "car_dealer")[:6]
    dealers = CarDealer.objects.select_related("location", "car_dealer")[:4]
    orders = Order.objects.select_related("car")[:5]

    total_cars = Car.objects.count()
    total_customers = Customer.objects.count()
    total_dealers = CarDealer.objects.count()
    total_orders = Order.objects.count()

    context = {
        "t": t,
        "lang": lang,
        "cars": cars,
        "dealers": dealers,
        "orders": orders,
        "total_cars": total_cars,
        "total_customers": total_customers,
        "total_dealers": total_dealers,
        "total_orders": total_orders,
    }
    return render(request, "home.html", context)