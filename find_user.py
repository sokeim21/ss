import asyncio
import sys
from telegram import Bot
from telegram.error import TelegramError

async def find_user_by_id(user_id: int, bot_token: str):
    """
    Находит информацию о пользователе по его Telegram ID
    
    Args:
        user_id: ID пользователя в Telegram
        bot_token: Токен Telegram бота
    """
    bot = Bot(token=bot_token)
    
    try:
        # Получаем информацию о пользователе
        # Примечание: бот может получить информацию только если:
        # 1. Пользователь писал боту
        # 2. Пользователь есть в общем чате с ботом
        # 3. Используем метод getChat для получения информации
        
        chat = await bot.get_chat(user_id)
        
        print("=" * 50)
        print(f"✅ НАЙДЕН ПОЛЬЗОВАТЕЛЬ:")
        print("=" * 50)
        print(f"📌 ID: {chat.id}")
        print(f"👤 Имя: {chat.first_name}")
        
        if chat.last_name:
            print(f"📝 Фамилия: {chat.last_name}")
        
        if chat.username:
            print(f"🔗 Username: @{chat.username}")
            print(f"🌐 Ссылка: https://t.me/{chat.username}")
        else:
            print(f"🌐 Ссылка: tg://user?id={chat.id}")
        
        if chat.bio:
            print(f"📄 Био: {chat.bio}")
        
        print(f"🤖 Тип: {chat.type}")
        print("=" * 50)
        
        return chat
        
    except TelegramError as e:
        error_msg = str(e)
        print("=" * 50)
        print(f"❌ ОШИБКА:")
        print("=" * 50)
        
        if "chat not found" in error_msg.lower():
            print(f"⚠️ Чат с ID {user_id} не найден")
            print("Причины:")
            print("• Пользователь никогда не писал боту")
            print("• Пользователь не состоит с ботом в общих чатах")
            print("• ID неверный")
        elif "forbidden" in error_msg.lower():
            print(f"⚠️ Доступ запрещен для ID {user_id}")
            print("Причина: Пользователь заблокировал бота")
        else:
            print(f"⚠️ Ошибка: {error_msg}")
        
        print("=" * 50)
        return None
    
    except Exception as e:
        print(f"❌ Неожиданная ошибка: {e}")
        return None

async def main():
    """Главная функция"""
    print("\n🔍 ПОИСК ПОЛЬЗОВАТЕЛЯ ПО TELEGRAM ID\n")
    
    # Запрашиваем токен бота
    bot_token = input("Введите токен бота: ").strip()
    
    if not bot_token:
        print("❌ Ошибка: Токен не может быть пустым")
        return
    
    print()  # Пустая строка для читаемости
    
    # Проверяем аргументы командной строки
    if len(sys.argv) > 1:
        # Режим: python find_user.py 123456789
        try:
            user_id = int(sys.argv[1])
            print(f"Ищу пользователя с ID: {user_id}\n")
            await find_user_by_id(user_id, bot_token)
        except ValueError:
            print("❌ Ошибка: Аргумент должен быть числовым ID")
            print("Использование: python find_user.py <ID>")
            print("Пример: python find_user.py 123456789")
    else:
        # Интерактивный режим
        while True:
            try:
                user_input = input("Введите ID пользователя (или 'exit' для выхода): ").strip()
                
                if user_input.lower() in ['exit', 'quit', 'q']:
                    print("👋 Выход из программы")
                    break
                
                user_id = int(user_input)
                print()  # Пустая строка для читаемости
                await find_user_by_id(user_id, bot_token)
                print()  # Пустая строка после результата
                
            except ValueError:
                print("❌ Ошибка: Введите числовой ID или 'exit' для выхода\n")
            except KeyboardInterrupt:
                print("\n👋 Выход из программы")
                break

if __name__ == "__main__":
    asyncio.run(main())
