import telebot
from telebot import types

# Используйте ваш токен, я оставил его как заглушку
bot = telebot.TeleBot('8270308413:AAEfGXab5h25ZESh3lgoZlOf-p1ZMVpFQNo')

# Храним состояние пользователя
user_state = {}

# --- ID Оксаны для отправки отчетов ---
# !!! ЗАМЕНИТЕ ЭТОТ ПЛЕЙСХОЛДЕР НА РЕАЛЬНЫЙ CHAT ID ОКСАНЫ !!!
OKSANA_CHAT_ID = 1045362378

# --- Словарь для хранения FILE_ID ---
PORTFOLIO_URLS = {
    "Редизайн мебели": [
        "https://sun9-70.userapi.com/s/v1/ig2/5uDZGYRse1effwFqEPXNmlBb-OGy7Sbm2JOU2FOBnZQdnECxFT00XgCD2qtiVTivYvY0jJCm9GlNL9LJz7oEIEUD.jpg?quality=95&as=32x57,48x85,72x128,108x192,160x284,240x427,360x640,480x853,540x960,640x1138,720x1280&from=bu&cs=720x0",  # 4 фото
        "https://sun9-65.userapi.com/s/v1/if2/wVlH2VJ5nezZPDyq20oUikDHypV7x6vDQ2gsAGZlzW4QGI78wYVR2LhtwgH6S8GNuUbFBvarVFGfB8Sn68nuHiX_.jpg?quality=95&as=32x18,48x27,72x40,108x61,160x90,240x135,360x202,480x270,540x304,640x360,720x405,1080x607,1280x720,1440x810,2560x1440&from=bu&cs=2560x0",
        "https://sun9-75.userapi.com/s/v1/if2/r4bORUUWeJFXH6r5kGSeQs1FxjDzk94TnglcRkXFgOUP21qrjfCIgEtv56gnGilfd7D90MHumNlVmZKvdD71ZEW1.jpg?quality=95&as=32x18,48x27,72x40,108x61,160x90,240x135,360x202,480x270,540x304,640x360,720x405,1080x607,1280x720,1440x810,2560x1440&from=bu&cs=2560x0",
        "https://sun9-26.userapi.com/s/v1/ig2/Tm7oTENZ4b-i_bS38w0hTPdeo1NVdvIgfJcuCuIDUXVYf1V3Jw-8wMa9vKHbMyXwzhopmfFZWP0W5jsVxW1MzGqp.jpg?quality=95&as=32x43,48x64,72x96,108x144,160x213,240x320,360x480,480x640,540x720,640x853,720x960,1080x1440,1200x1600&from=bu&cs=1200x0",
    ],
    "Декор стен": [
        "https://sun9-73.userapi.com/s/v1/if2/f4vqaEJLgLAvSYhz0aB1cE2InEJ84Stxpe6SjXDzQ7swWc4Y3u8hV3xSUG5M6m_q7ffDU6ICe5yAmHYYxiAzRH8U.jpg?quality=95&as=32x18,48x27,72x40,108x61,160x90,240x135,360x202,480x270,540x304,640x360,720x405,1080x607,1280x720&from=bu&cs=1280x0",  # 2 фото
        "https://sun9-62.userapi.com/s/v1/ig2/dPGyMatSW52TTSwFzQBsjH4wh92Dzna2eW_Sxo7pZNCOUr9WynTOu34fHjUs_YRMu_nCfcZnuRY6hxoFhXTinh6p.jpg?quality=95&as=32x71,48x107,72x160,108x240,160x355,240x533,360x799,480x1065,540x1198,640x1420,720x1598,721x1600&from=bu&cs=721x0",
    ],
    "Картину": [
        "https://sun9-87.userapi.com/s/v1/ig2/WM0kES4rZLWHKICvItnhvvuBL8LY08VUJ20XC5LPe8L-WkENZV6xHcETgDj8ndjs1ig3CEKZoP1zgxqGCtH3PlIg.jpg?quality=95&as=32x43,48x64,72x96,108x144,160x213,240x320,360x480,480x640,540x720,640x853,720x960,1080x1440,1200x1600&from=bu&cs=1200x0",  # 3 фото
        "https://sun9-38.userapi.com/s/v1/ig2/3yhgLldGvPZn9SIb0Oe7dLKPp_ACi7-UIabzqi0huVVrvICYPRUQZ8nP_bCrPbLmJvTPVKR8wOGM4tpBa2LwiKB7.jpg?quality=95&as=32x57,48x85,72x128,108x192,160x284,240x427,360x640,480x853,540x960,640x1138,720x1280,1080x1920,1280x2276,1440x2560&from=bu&cs=1440x0",
        "https://sun9-24.userapi.com/s/v1/ig2/oIIIc3OnmJ5qtqdQE2qYf6kWW1cBo9ZyVXxUn-uwq0FFfAiW8LxeC3DUzxAoRw0H9UbEFu5OO6y-cbIzbOmiTzbR.jpg?quality=95&as=32x57,48x85,72x128,108x192,160x284,240x427,360x640,480x853,540x960,640x1138,720x1280,1080x1920,1280x2276,1440x2560&from=bu&cs=1440x0"
        ]
}
# --- ТАБЛИЦА РАСЦЕНОК ДЛЯ РЕДИЗАЙНА МЕБЕЛИ ---
FURNITURE_PRICES = {
    "Большой шкаф": {
    "Хорошее / как новый": {
                        "Легкое восстановление": 18000,
                        "Покраска с тонировкой": 30000,
                        "Сложное окрашивание с росписью": 45000,
                    },
                 "Среднее": {
                        "Легкое восстановление": 20000,
                        "Покраска с тонировкой": 35000,
                        "Сложное окрашивание с росписью": 50000,
                    },
                    "Плохое / рухлядь": {
                        "Легкое восстановление": 20000,
                        "Покраска с тонировкой": 35000,
                        "Сложное окрашивание с росписью": 60000,
                    },
                },
                "Комод / этажерка": {
                    "Хорошее / как новый": {
                        "Легкое восстановление": 10000,
                        "Покраска с тонировкой": 18000,
                        "Сложное окрашивание с росписью": 25000,
                    },
                    "Среднее": {
                        "Легкое восстановление": 12000,
                        "Покраска с тонировкой": 20000,
                        "Сложное окрашивание с росписью": 30000,
                    },
                    "Плохое / рухлядь": {
                        "Легкое восстановление": 12000,
                        "Покраска с тонировкой": 20000,
                        "Сложное окрашивание с росписью": 35000,
                    },
                },
                "Стол / стул": {
                    "Хорошее / как новый": {
                        "Легкое восстановление": 8000,
                        "Покраска с тонировкой": 12000,
                        "Сложное окрашивание с росписью": 18000,
                    },
                    "Среднее": {
                        "Легкое восстановление": 10000,
                        "Покраска с тонировкой": 15000,
                        "Сложное окрашивание с росписью": 22000,
                    },
                    "Плохое / рухлядь": {
                        "Легкое восстановление": 10000,
                        "Покраска с тонировкой": 15000,
                        "Сложное окрашивание с росписью": 28000,
                    },
                },
                "Жардиньерка / консоль / тумба / сундук": {
                    "Хорошее / как новый": {
                        "Легкое восстановление": 6000,
                        "Покраска с тонировкой": 10000,
                        "Сложное окрашивание с росписью": 16000,
                    },
                    "Среднее": {
                        "Легкое восстановление": 8000,
                        "Покраска с тонировкой": 13000,
                        "Сложное окрашивание с росписью": 20000,
                    },
                    "Плохое / рухлядь": {
                        "Легкое восстановление": 8000,
                        "Покраска с тонировкой": 13000,
                        "Сложное окрашивание с росписью": 25000,
                    },
                }
            }



# --- Функция для создания клавиатуры ---
def create_keyboard(options):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    for opt in options:
        markup.add(types.KeyboardButton(opt))
    # Кнопка начать заново
    markup.add(types.KeyboardButton("🔄 Начать заново"))
    return markup


import re


# --- Функция для экранирования Markdown-символов ---
def escape_markdown(text):
    """Экранирует специальные символы Markdown V2, чтобы избежать ошибок парсинга."""
    # Символы, которые нужно экранировать: _ * [ ] ( ) ~ ` > # + - = | { } . !
    # Мы будем экранировать только те, которые наиболее вероятно могут встретиться
    # в именах, никах и введенных числах (точки, минусы).

    # Заменяем только символы, которые могут сломать ваш текущий Markdown
    text = re.sub(r'([_*[\]()~`>#+\-=|{}.!])', r'\\\1', text)

    # Также убираем лишние символы форматирования, которые могли остаться от предыдущих шагов
    text = text.replace('\\\\*', '*')  # Не даем случайно заэкранировать звёздочки

    return text

# --- Старт ---
@bot.message_handler(commands=['start'])
def main(message):
    chat_id = message.chat.id
    user_state[chat_id] = {"step": "start"}

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("Да"))

    bot.send_message(
        chat_id,
        f"Привет, {message.from_user.first_name} 👋\n"
        "Чтобы рассчитать стоимость проекта, нужно ответить на несколько вопросов.\nВы готовы?",
        reply_markup=markup
    )


# --- Готовность (ИСПРАВЛЕНО УСЛОВИЕ!) ---
@bot.message_handler(
    func=lambda message: message.text == "Да" and user_state.get(message.chat.id, {}).get("step") == "start")
def ask_service(message):
    chat_id = message.chat.id
    if chat_id not in user_state:
        user_state[chat_id] = {}
    user_state[chat_id]["step"] = "service"

    options = ["Редизайн мебели", "Декор стен", "Картину"]
    markup = create_keyboard(options)

    bot.send_message(chat_id, "Что вы хотите?", reply_markup=markup)

# --- Выбор услуги (ВОССТАНОВЛЕННЫЙ ОБРАБОТЧИК) ---
@bot.message_handler(func=lambda message: message.text in ["Редизайн мебели", "Декор стен", "Картину"])
def handle_service(message):
    chat_id = message.chat.id
    if chat_id not in user_state:
        user_state[chat_id] = {}
    user_state[chat_id]["service"] = message.text

    if message.text == "Редизайн мебели":
        ask_furniture_size(message)
    elif message.text == "Декор стен":
        ask_wall_style(message)
    elif message.text == "Картину":
        ask_painting_style(message)


# Пример функции с send_media_group
def ask_furniture_size(message):
    chat_id = message.chat.id
    user_state[chat_id]["step"] = "furniture_size"

    # 1. ОТПРАВКА 4 ФОТОГРАФИЙ ОДНИМ АЛЬБОМОМ
    if "Редизайн мебели" in PORTFOLIO_URLS:
        media = []
        urls = PORTFOLIO_URLS["Редизайн мебели"]

        # Добавляем фото в список InputMediaPhoto
        for i, url in enumerate(urls):
            caption_text = "Примеры редизайна мебели 🎨" if i == 0 else None

            # types.InputMediaPhoto принимает ID или URL
            media.append(
                types.InputMediaPhoto(media=url, caption=caption_text)
            )

        # Отправляем альбом
        bot.send_media_group(chat_id, media)

    # Отправляем вопрос
    text = (
        "Чтобы рассчитать стоимость, уточните примерный размер мебели:\n\n"
        "🪞 Большой шкаф / буфет — крупногабаритная мебель.\n"
        "🗄 Комод / этажерка — средний размер.\n"
        "🪑 Стол / стул — плоская поверхность, на ножках.\n"
        "🌿 Жардиньерка / консоль / тумба / сундук — небольшие предметы."
    )

    options = ["Большой шкаф", "Комод / этажерка", "Стол / стул", "Жардиньерка / консоль / тумба / сундук"]
    markup = create_keyboard(options)

    bot.send_message(chat_id, text, reply_markup=markup)

# --- Обработка размера мебели и вопрос о состоянии ---
@bot.message_handler(func=lambda message: user_state.get(message.chat.id, {}).get("step") == "furniture_size")
def handle_furniture_size(message):
    chat_id = message.chat.id
    size = message.text

    # Проверка на кнопки, которые не относятся к размеру
    valid_options = ["Большой шкаф", "Комод / этажерка", "Стол / стул", "Жардиньерка / консоль / тумба / сундук"]
    if size not in valid_options:
        if size != "🔄 Начать заново":
            bot.send_message(chat_id, "Пожалуйста, выберите один из предложенных размеров.")
        return # Вернуться и ждать корректного ответа

    user_state[chat_id]["furniture_size"] = size
    user_state[chat_id]["step"] = "furniture_condition"

    text = (
        "Спасибо! Уточните, пожалуйста, **состояние предмета мебели**:\n\n"
        "😋 **Хорошее / как новый:** Нет серьезных дефектов, не требуется сложный ремонт.\n\n"
        "😳 **Среднее:** Есть небольшие недочеты, царапины, сколы или трещины.\n\n"
        "💀 **Плохое / рухлядь:** Требуется серьезный ремонт, возможно, отсутствуют элементы (фурнитура, ножки)."
    )

    options = ["Хорошее / как новый", "Среднее", "Плохое / рухлядь"]
    markup = create_keyboard(options)

    bot.send_message(chat_id, text, reply_markup=markup, parse_mode="Markdown")

# --- Обработка состояния и вопрос о виде редекора (ВЫНЕСЕНО) ---
@bot.message_handler(func=lambda message: user_state.get(message.chat.id, {}).get("step") == "furniture_condition")
def handle_furniture_condition(message):
        chat_id = message.chat.id
        condition = message.text

        valid_options = ["Хорошее / как новый", "Среднее", "Плохое / рухлядь"]
        if condition not in valid_options:
            if condition != "🔄 Начать заново":
                bot.send_message(chat_id, "Пожалуйста, выберите одно из предложенных состояний.")
            return

        user_state[chat_id]["furniture_condition"] = condition
        user_state[chat_id]["step"] = "redecor_type"

        text = (
            "Отлично! Какой **вид редекора** вы планируете? (Чем сложнее, тем выше стоимость):\n\n"
            "✨ **Легкое восстановление:** Минимальная чистка, устранение мелких дефектов, покрытие лаком/воском.\n\n"
            "🎨 **Покраска с тонировкой:** Полная подготовка, однотонное или двухцветное окрашивание, финишное покрытие.\n\n"
            "🌟 **Сложное окрашивание с росписью:** Несколько цветов, трафареты, ручная роспись, сложные эффекты (например, патина)."
        )

        options = ["Легкое восстановление", "Покраска с тонировкой", "Сложное окрашивание с росписью"]
        markup = create_keyboard(options)

        bot.send_message(chat_id, text, reply_markup=markup, parse_mode="Markdown")



            # ❗❗❗ ТУТ БУДЕТ ЛОГИКА РАСЧЕТА ПО ВАШЕЙ ТАБЛИЦЕ ❗❗❗

# --- Обработка вида редекора и ФИНАЛЬНЫЙ РАСЧЕТ ДЛЯ МЕБЕЛИ ---
@bot.message_handler(func=lambda message: user_state.get(message.chat.id, {}).get("step") == "redecor_type")
def handle_redecor_type(message):
                chat_id = message.chat.id
                redecor_type = message.text
                user_data = user_state[chat_id]

                valid_options = ["Легкое восстановление", "Покраска с тонировкой", "Сложное окрашивание с росписью"]
                if redecor_type not in valid_options:
                    if redecor_type != "🔄 Начать заново":
                        bot.send_message(chat_id, "Пожалуйста, выберите один из видов редекора.")
                    return

                user_data["redecor_type"] = redecor_type

                # 1. Получаем все три параметра
                size = user_data.get("furniture_size")
                condition = user_data.get("furniture_condition")

                total = 0  # Инициализируем общую стоимость

                try:
                    # 2. Ищем цену в многоуровневом словаре: Тип -> Состояние -> Вид редекора
                    total = FURNITURE_PRICES[size][condition][redecor_type]
                    user_data["total_price"] = total  # Сохраняем цену для отчета Оксане

                    # 3. Отправляем финальную цену пользователю
                    bot.send_message(
                        chat_id,
                        f"✅ **Предварительный расчет готов!**\n"
                        f"Тип: {size}\n"
                        f"Состояние: {condition}\n"
                        f"Вид работ: {redecor_type}\n\n"
                        f"💰 **Стоимость вашего проекта:** {total:,.0f} руб.",
                        reply_markup=create_keyboard([]),
                        parse_mode="Markdown"
                    )

                except KeyError as e:
                    # Если что-то пошло не так (неверный ключ в таблице, что маловероятно)
                    print(f"Ошибка при поиске цены: {e}")
                    bot.send_message(
                        chat_id,
                        "Произошла ошибка при расчете. Пожалуйста, начните заново или свяжитесь с Оксаной напрямую для ручного расчета."
                    )
                    user_data["total_price"] = 0

                # 4. Переходим к вопросу об отправке отчета Оксане
                user_state[chat_id]["step"] = "ask_oksana"
                ask_contact_oksana(chat_id)


            # После расчета:
            # 1. Показать цену пользователю
            # 2. Вызвать ask_contact_oksana(chat_id)




# --- Декор стен (отправка 2 фото в одном сообщении) ---
def ask_wall_style(message):
    chat_id = message.chat.id
    user_state[chat_id]["step"] = "wall_technique"

    # 1. Отправляем 2 фотографии одним альбомом
    if "Декор стен" in PORTFOLIO_URLS:
        media = []
        urls = PORTFOLIO_URLS["Декор стен"]

        for i, url in enumerate(urls):
            caption_text = "Примеры трафаретной техники для стен 🖌️" if i == 0 else None
            media.append(
                types.InputMediaPhoto(media=url, caption=caption_text)
            )

        bot.send_media_group(chat_id, media)

    text = (
        "🎨 Я работаю в трафаретной технике — авторский способ нанесения рисунка на стены "
        "с помощью специальных трафаретов и декоративных покрытий.\n\n"
        "📌 Однослойная техника — используется один декоративный слой, результат лёгкий, фактурный.\n\n"
        "🌿 Многослойная техника — несколько слоёв, более насыщенный и объёмный результат."
    )

    options = ["Однослойная техника", "Многослойная техника"]
    markup = create_keyboard(options)

    bot.send_message(chat_id, text, reply_markup=markup)


# --- Картина (отправка 3 фото в одном сообщении) ---
def ask_painting_style(message):
    chat_id = message.chat.id
    user_state[chat_id]["step"] = "painting_technique"

    # 1. Отправляем 3 фотографии одним альбомом
    if "Картину" in PORTFOLIO_URLS:
        media = []
        urls = PORTFOLIO_URLS["Картину"]

        for i, url in enumerate(urls):
            caption_text = "Примеры стилей картин 🖼️" if i == 0 else None
            media.append(
                types.InputMediaPhoto(media=url, caption=caption_text)
            )

        bot.send_media_group(chat_id, media)

    text = (
        "🎨 Выберите стиль картины:\n\n"
        "🖌 Гладкое — ровная поверхность, без фактурных деталей, лёгкий современный стиль.\n\n"
        "🎨 Легкая фактура — небольшие объёмные элементы, текстура добавляет выразительности.\n\n"
        "🌟 Многослойная техника — сложная фактура с несколькими слоями краски, объёмные детали."
    )

    options = ["Гладкое", "Легкая фактура", "Многослойная техника"]
    markup = create_keyboard(options)

    bot.send_message(chat_id, text, reply_markup=markup)


# --- Навигация (начать заново) ---
@bot.message_handler(func=lambda message: message.text == "🔄 Начать заново")
def handle_restart(message):
    main(message)


# --- Выбор техники для стен ---
@bot.message_handler(func=lambda message: user_state.get(message.chat.id, {}).get("step") == "wall_technique")
def handle_wall_technique(message):
    chat_id = message.chat.id
    user_state[chat_id]["wall_style"] = message.text
    user_state[chat_id]["step"] = "wall_area"

    bot.send_message(
        chat_id,
        "Введите площадь поверхности в квадратных метрах.\n"
        "Для этого умножьте длину на ширину в метрах и введите одним числом. Например: 2 * 3 = 6",
        reply_markup=create_keyboard([])
    )


# --- Ввод площади для стен ---
@bot.message_handler(func=lambda message: user_state.get(message.chat.id, {}).get("step") == "wall_area")
def handle_wall_area(message):
    chat_id = message.chat.id
    try:
        area = float(message.text.replace(',', '.'))
    except ValueError:
        bot.send_message(
            chat_id,
            "Пожалуйста, введите число. Например: 2 * 3 = 6",
            reply_markup=create_keyboard([])
        )
        return

    user_state[chat_id]["area"] = area
    technique = user_state[chat_id].get("wall_style")
    price_per_m2 = 3500 if technique == "Однослойная техника" else 5000
    total = area * price_per_m2

    bot.send_message(
        chat_id,
        f"Вы ввели площадь: {area} м².\nСтоимость вашего проекта: {total:,.0f} руб. 💰",
        reply_markup=create_keyboard([])
    )
    user_state[chat_id]["step"] = "ask_oksana"
    ask_contact_oksana(chat_id)


# --- Выбор техники для картины ---
@bot.message_handler(func=lambda message: user_state.get(message.chat.id, {}).get("step") == "painting_technique")
def handle_painting_technique(message):
    chat_id = message.chat.id
    user_state[chat_id]["painting_style"] = message.text
    user_state[chat_id]["step"] = "painting_area"

    bot.send_message(
        chat_id,
        "Введите площадь картины в квадратных метрах.\n"
        "Для этого умножьте длину на ширину в метрах и введите одним числом. Например: 1.5 * 1 = 1.5",
        reply_markup=create_keyboard([])
    )


# --- Ввод площади для картины ---
@bot.message_handler(func=lambda message: user_state.get(message.chat.id, {}).get("step") == "painting_area")
def handle_painting_area(message):
    chat_id = message.chat.id
    try:
        area = float(message.text.replace(',', '.'))
    except ValueError:
        bot.send_message(
            chat_id,
            "Пожалуйста, введите число. Например: 1.5 * 1 = 1.5",
            reply_markup=create_keyboard([])
        )
        return

    user_state[chat_id]["area"] = area
    style = user_state[chat_id].get("painting_style")
    if style == "Гладкое":
        price_per_m2 = 25000
    elif style == "Легкая фактура":
        price_per_m2 = 35000
    else:  # Многослойная техника
        price_per_m2 = 45000

    total = area * price_per_m2
    bot.send_message(
        chat_id,
        f"Вы ввели площадь: {area} м².\nСтоимость вашего проекта: {total:,.0f} руб. 💰",
        reply_markup=create_keyboard([])
    )
    user_state[chat_id]["step"] = "ask_oksana"
    ask_contact_oksana(chat_id)


@bot.message_handler(
    content_types=['photo', 'text'],
    func=lambda message: user_state.get(message.chat.id, {}).get("step") == "collecting_contact_and_photos"
)
def handle_contact_and_photos(message):
    chat_id = message.chat.id
    user_data = user_state.get(chat_id, {})

    # 1. Приоритетная обработка кнопки "Готово, отправить отчет"
    if message.text == "✅ Готово, отправить отчет":

        # Отправляем отчет, даже если список collected_photos пуст
        send_final_report_to_oksana(chat_id, user_data)
        user_state[chat_id]["step"] = "done"  # Завершаем диалог
        return  # Важно: завершаем выполнение функции


    # 2. Обработка полученных фотографий
    elif message.content_type == 'photo':
        # ... (ваш код для обработки фото остается здесь) ...
        photo_id = message.photo[-1].file_id

        # Убедимся, что user_data["collected_photos"] существует, если это первое фото
        if "collected_photos" not in user_data:
            user_data["collected_photos"] = []

        user_data["collected_photos"].append(photo_id)

        # Отправляем подтверждение, что фото принято
        bot.send_message(chat_id, "Фотография принята! 🖼️")

        # Не завершаем диалог, ждем кнопку "Готово"

    # 3. Обработка всего остального текста (напоминание)
    elif message.content_type == 'text':
        # Если пришел любой другой текст, но не кнопка "Готово", напоминаем
        bot.send_message(chat_id, "Пожалуйста, присылайте фото или нажмите кнопку **'✅ Готово, отправить отчет'**.",
                         parse_mode="Markdown")

    # Если бот получил контент, который не является фото или текстом (например, стикер), он просто проигнорируется.

# --- Вопрос про Оксану (ОБНОВЛЕНО) ---
def ask_contact_oksana(chat_id):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    # Кнопки: "Да, отправить отчет" и "Нет, спасибо"
    markup.add(types.KeyboardButton("✅ Да, отправить отчет"), types.KeyboardButton("❌ Нет, спасибо"))

    # Новый, более активный вопрос
    bot.send_message(
        chat_id,
        "Отправить Оксане **полный отчет по проекту** с расчетом стоимости и вашим фото (следующий шаг) для начала работы? 🚀",
        reply_markup=markup,
        parse_mode="Markdown"
    )

# --- НОВАЯ ФУНКЦИЯ: Запрос номера телефона ---
def ask_phone(chat_id):
    user_state[chat_id]["step"] = "ask_phone"
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    # Используем request_contact=True для лучшего пользовательского опыта
    markup.add(types.KeyboardButton("📞 Отправить мой номер телефона", request_contact=True))
    markup.add(types.KeyboardButton("❌ Отказаться от отправки")) # Опция для отказа

    bot.send_message(
        chat_id,
        "Для связи с Оксаной, пожалуйста, **поделитесь своим номером телефона**, нажав кнопку ниже. Это гарантирует, что она сможет вам написать.",
        reply_markup=markup,
        parse_mode="Markdown"
    )

# --- НОВАЯ ФУНКЦИЯ: Запрос фото и ТЗ ---
def start_photo_collection(chat_id, user_data):
    service_type = user_data.get("service", "Неизвестно")

    # 1. Меняем состояние и инициализируем список фото
    user_data["step"] = "collecting_contact_and_photos"
    user_data["collected_photos"] = []

    # 2. Определяем переменную photo_prompt
    photo_prompt = ""
    if service_type == "Редизайн мебели":
        photo_prompt = "Пожалуйста, отправьте **3-4 фото мебели** с разных сторон."
    elif service_type == "Декор стен":
        photo_prompt = "Пожалуйста, отправьте **1-2 фото стены** (поверхности) для оценки."
    elif service_type == "Картину":
        photo_prompt = "Пожалуйста, отправьте **фото интерьера**, где будет висеть картина, для подбора стиля."

    # 3. Отправляем ОДНО сообщение с запросом фото и кнопкой "Готово"
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add(types.KeyboardButton("✅ Готово, отправить отчет"))

    full_prompt_text = (
        "Отлично! Теперь последний шаг перед отправкой отчета Оксане.\n\n"
        f"{photo_prompt}\n\n"
        "После того как отправите все фотографии, нажмите кнопку **'Готово, отправить отчет'**."
    )

    bot.send_message(
        chat_id,
        full_prompt_text,
        reply_markup=markup,
        parse_mode="Markdown"
    )

# --- Ответ на вопрос про Оксану (ОБНОВЛЕНО: Только запрос фото/ТЗ) ---
@bot.message_handler(func=lambda message: user_state.get(message.chat.id, {}).get("step") == "ask_oksana")
def handle_oksana_response(message):
    chat_id = message.chat.id
    response = message.text

    if response == "✅ Да, отправить отчет":
        # Мы переходим к новому шагу: запросу номера телефона
        ask_phone(chat_id)
    elif response == "❌ Нет, спасибо":
        # ... (логика "Нет, спасибо" остается прежней)
        markup = types.ReplyKeyboardRemove()
        bot.send_message(
            chat_id,
            "Хорошо! Если захотите обсудить позже, просто запустите бота снова с помощью команды /start.",
            reply_markup=markup
        )
        user_state[chat_id]["step"] = "done"
    else:
        ask_contact_oksana(chat_id)
        return

# --- НОВЫЙ ОБРАБОТЧИК: Обработка номера телефона ---
@bot.message_handler(
    content_types=['text', 'contact'],
    func=lambda message: user_state.get(message.chat.id, {}).get("step") == "ask_phone"
)
def handle_phone(message):
    chat_id = message.chat.id
    user_data = user_state[chat_id]
    phone = "Номер не предоставлен"  # Дефолтное значение

    if message.content_type == 'contact':
        # 1. Пользователь нажал кнопку "Отправить мой номер телефона"
        phone = message.contact.phone_number
        user_data["phone"] = phone
        bot.send_message(chat_id, f"✅ Номер {phone} принят.", reply_markup=types.ReplyKeyboardRemove())
        # Переходим к сбору фото
        start_photo_collection(chat_id, user_data)

    elif message.text == "❌ Отказаться от отправки":
        # 2. Пользователь отказался
        user_data["phone"] = phone # "Номер не предоставлен"
        bot.send_message(chat_id, "Хорошо, номер не будет отправлен. Оксана, возможно, с вами не свяжется.", reply_markup=types.ReplyKeyboardRemove())
        # Переходим к сбору фото
        start_photo_collection(chat_id, user_data)

    elif message.content_type == 'text':
        # 3. Пользователь ввел номер вручную (простая валидация)
        # Проверяем, что текст похож на номер телефона (простая регулярка)
        if re.match(r'^(\+7|8|\+3)\s?\(?\d{3}\)?\s?\d{3}[- ]?\d{2}[- ]?\d{2}$', message.text.strip()) or len(message.text.strip()) > 5:
            phone = message.text.strip()
            user_data["phone"] = phone
            bot.send_message(chat_id, f"✅ Номер {phone} принят.", reply_markup=types.ReplyKeyboardRemove())
            # Переходим к сбору фото
            start_photo_collection(chat_id, user_data)
        else:
            # Остаемся в этом шаге, просим повторить
            bot.send_message(
                chat_id,
                "Пожалуйста, нажмите на кнопку '📞 Отправить мой номер телефона' или введите номер вручную."
            )
            return



# --- Отправка финального отчета Оксане (ЗАВЕРШЕННАЯ ЛОГИКА) ---
def send_final_report_to_oksana(chat_id, user_data):
    # Проверка, что ID Оксаны установлен
    if OKSANA_CHAT_ID is None or OKSANA_CHAT_ID == 123456789:  # Используйте 123456789 как безопасный плейсхолдер
        bot.send_message(chat_id, "Ошибка: ID Оксаны не настроен. Пожалуйста, сообщите администратору.")
        return

    # 1. Составление текста отчета

    # --- ВНУТРИ send_final_report_to_oksana ---

    # 1. Составление текста отчета
    user_info = bot.get_chat_member(chat_id, chat_id).user
    user_name = f"{user_info.first_name}"
    if user_info.username:
        user_name += f" (@{user_info.username})"

    # Экранируем ник пользователя, чтобы *ник* не ломал форматирование
    user_name = escape_markdown(user_name)

    service_type = user_data.get("service", "Неизвестно")

    report_text = f"🔔 **НОВЫЙ ЛИД И ТЗ** 🔔\n\n"
    report_text += f"👤 **Клиент:** {user_name}\n"


    # !!! ВСТАВЛЯЕМ СЮДА: ДОБАВЛЕНИЕ НОМЕРА ТЕЛЕФОНА !!!
    phone_number = user_data.get("phone", "Номер не предоставлен")
    report_text += f"📞 **Телефон:** {escape_markdown(phone_number)}\n\n"
    # !!! КОНЕЦ ВСТАВКИ !!!

    service_type = user_data.get("service", "Неизвестно")
    report_text += f"🛠️ **Услуга:** {escape_markdown(service_type)}\n\n"

    # Детализация по услугам

    # Инициализируем переменные, чтобы не было ошибки NameError
    total = 0
    style = user_data.get("wall_style") or user_data.get("painting_style")
    area = user_data.get("area", 0)

    if service_type == "Декор стен":
        style = user_data.get("wall_style", "N/A")
        area = user_data.get("area", 0)

        # --- ЛОГИКА РАСЧЕТА ---
        price_per_m2 = 3500 if style == "Однослойная техника" else 5000
        total = area * price_per_m2
        # --- КОНЕЦ ЛОГИКИ ---

        report_text += f"🌟️ **Техника:** {escape_markdown(style)}\n"
        report_text += f"🔢️ **Площадь:** {escape_markdown(str(area))} м²\n"
        report_text += f"💰 **Предв. стоимость:** {escape_markdown(f'{total:,.0f}')} руб.\n"

    elif service_type == "Картину":
        style = user_data.get("painting_style", "N/A")
        area = user_data.get("area", 0)

        # --- ЛОГИКА РАСЧЕТА ---
        if style == "Гладкое":
            price_per_m2 = 25000
        elif style == "Легкая фактура":
            price_per_m2 = 35000
        else:
            price_per_m2 = 45000
        total = area * price_per_m2
        # --- КОНЕЦ ЛОГИКИ ---

        report_text += f"🍎️ **Стиль:** {escape_markdown(style)}\n"
        report_text += f"🔢️ **Площадь:** {escape_markdown(str(area))} м²\n"
        report_text += f"💰 **Предв. стоимость:** {escape_markdown(f'{total:,.0f}')} руб.\n"


    elif service_type == "Редизайн мебели":

        size = user_data.get("furniture_size", "Не указан")

        condition = user_data.get("furniture_condition", "Не указан")

        redecor_type = user_data.get("redecor_type", "Не указан")

        # Извлекаем рассчитанную цену

        total = user_data.get("total_price", 0)

        report_text += f"🪑️️ **Тип:** {escape_markdown(size)}\n"

        report_text += f"✨ **Состояние:** {escape_markdown(condition)}\n"

        report_text += f"🪚 **Вид работ:** {escape_markdown(redecor_type)}\n"

        # Проверяем, есть ли цена, и выводим ее

        if total > 0:

            report_text += f"💰 **Предв. стоимость:** {escape_markdown(f'{total:,.0f}')} руб.\n"

        else:

            # Это сообщение оставим на случай ошибки в расчете

            report_text += "❗️ **Требуется ручной расчет** (цена не найдена в таблице).\n"

        # 2. Логика отправки отчета Оксане (текст + медиа или только текст)
        # !!! Этот блок должен быть выровнен с if/elif service_type !!!
    collected_photos = user_data.get("collected_photos", [])

    if collected_photos:
            # 2.1. Отправка с медиа
            media = []

            # Первое фото с основным текстом
            media.append(
                types.InputMediaPhoto(media=collected_photos[0], caption=report_text, parse_mode="Markdown")
            )

            # Остальные фото без текста
            for photo_id in collected_photos[1:]:
                media.append(types.InputMediaPhoto(media=photo_id))

            # Отправляем альбом Оксане
            try:
                bot.send_media_group(OKSANA_CHAT_ID, media)
            except Exception as e:
                # Если не удалось отправить альбом, отправляем текст отдельно
                print(f"Ошибка при отправке медиа-группы: {e}")
                bot.send_message(OKSANA_CHAT_ID, report_text, parse_mode="Markdown")

    else:
            # 2.2. Отправка только текста Оксане (если фото нет)
            bot.send_message(OKSANA_CHAT_ID, report_text, parse_mode="Markdown")

        # 3. Финальное сообщение пользователю (подтверждение)
        # !!! ЭТОТ БЛОК ТАКЖЕ ДОЛЖЕН БЫТЬ ВЫРОВНЕН С if/elif service_type !!!

        # Создаем клавиатуру только с одной кнопкой "Начать заново"
    final_markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    final_markup.add(types.KeyboardButton("🔄 Начать заново"))

    bot.send_message(
            chat_id,
            "🎉 **ГОТОВО!** Ваш отчет и все материалы отправлены Оксане. Она свяжется с вами в ближайшее время. Вот ее личный ник: *@Kurashart79*, если хотите написать ей сами.",
            reply_markup=final_markup,
            parse_mode="Markdown"
        )
bot.polling(none_stop=True)