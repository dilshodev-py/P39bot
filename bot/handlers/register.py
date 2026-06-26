from aiogram import F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardRemove

from bot.buttons.reply import contact_button, location_button
from bot.dispatcher import dp
from bot.states import UserState


@dp.message(F.text == "Register 👤️️️️️️")
async def register_handler(message: Message , state: FSMContext):
    await state.set_state(UserState.fullname)
    await message.answer("To'liq ism familyani kiriting")

@dp.message(UserState.fullname)
async def fullname_handler(message: Message,state: FSMContext):
    fullname = message.text
    await state.set_data({"fullname" : fullname})
    await state.set_state(UserState.age)
    await message.answer("Yoshingizni kiriting !")

@dp.message(UserState.age)
async def age_handler(message: Message,state: FSMContext):
    age = message.text
    await state.update_data({"age" : age})
    await state.set_state(UserState.phone_number)
    await message.answer("Telefon raqamni yuborish uchun quydagi tugmani bosing !" , reply_markup=contact_button())



@dp.message(UserState.phone_number)
async def phone_handler(message: Message,state: FSMContext):
    phone_number = message.contact.phone_number
    await state.update_data({"phone_number" : phone_number})
    await state.set_state(UserState.location)
    await message.answer("Locatsiyani yuborish uchun quydagi tugmani bosing !" , reply_markup=location_button())


@dp.message(UserState.location)
async def phone_handler(message: Message,state: FSMContext):
    latitude = message.location.latitude
    longitude = message.location.longitude
    await state.update_data({"latitude" : latitude , "longitude": longitude})
    user_data = await state.get_data()
    await state.clear()

    info_text = f"""
Ismi: {user_data.get("fullname")}
yoshi: {user_data.get("age")}
telefoni: {user_data.get("phone_number")}
lcoation koordinate: {user_data.get("latitude")},{user_data.get("longitude")}
"""
    await message.answer(info_text , reply_markup=ReplyKeyboardRemove())

