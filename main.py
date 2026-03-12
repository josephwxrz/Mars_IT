import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message
from datetime import datetime
API_TOKEN = '8743086380:AAGtJ5ZlK5aru3POUMAefhus52fYehVnWmo'
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer('Assalomu aleykum')
    await message.reply('Again')

# @dp.message(Command('iftar'))
# async def iftar_handler(message: Message):
#     await message.answer('Iftar time is 18:16 PM')

# @dp.message(F.text == 'time')
# async def time_handler(message: Message):
#     current_time = datetime.now().strftime("%H:%M")
#     await message.answer(current_time)

# async def main():
#     await dp.start_polling(bot)

# 1 monday
@dp.message(F.text == 'Monday')
async def mon_handler(message: Message):
    await message.answer('')




#2 tuesday
@dp.message(F.text == 'Tuesday')
async def tue_handler(message: Message):
    await message.answer('Today is Tuesday')



@dp.message(F.text == 'wednesday')
async def wed_handler(message: Message):
    await message.answer('Today is Wednesday')



@dp.message(F.text == 'thursday')
async def thu_handler(message: Message):
    await message.answer('Today is Thursday')


@dp.message(F.text == 'friday')
async def fri_handler(message: Message):
    await message.answer('Today is Friday')

@dp.message(F.text == 'saturday')
async def sat_handler(message: Message):
    await message.answer('Today is Saturday')

@dp.message(F.text == 'sunday')
async def sun_handler(message: Message):
    await message.answer('Today is Sunday')


if __name__ == '__main__':
    print('Bot is running')
    asyncio.run(main())