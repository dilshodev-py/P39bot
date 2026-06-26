from aiogram import F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery, BotCommand
from aiogram.utils.i18n import gettext as _, I18n
from aiogram.utils.i18n import lazy_gettext as __
from sqlalchemy import insert

from bot.buttons.reply import menu_btn, lang_btn
from bot.dispatcher import dp
from db.modules import User, session


@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.bot.set_my_commands([
        BotCommand(command="/start" , description="Qayta boshlash"),
        BotCommand(command="/help" , description="Yordam olish uchun"),
    ])
    qry  =insert(User).values(chat_id=message.from_user.id , fullname=message.from_user.full_name)
    session.execute(qry)
    session.commit()

    await message.answer(_("Hello, {}!").format(message.from_user.full_name) , reply_markup=menu_btn())



@dp.message(F.text == __("Change language"))
async def lang_btn_handler(message: Message , state : FSMContext , i18n : I18n):
    locale = await state.get_value('locale')
    print(locale)
    print(i18n.current_locale)

    await message.answer(text=_("Choose current lang edit") , reply_markup=lang_btn())


@dp.message(F.text.in_({"Uzbek" , "English" , "Russian"}))
async def choose_lang_handler(message: Message , state : FSMContext , i18n: I18n):
    map_ = {
        "Uzbek": "uz",
        "English": "en",
        "Russian": "ru",
    }
    code = map_.get(message.text)
    i18n.current_locale  = code
    await state.update_data({"locale": code})
    await message.answer(_("Success lang changed!"), reply_markup=menu_btn())

#
# @dp.callback_query(F.data == "1")
# async def one_handler(callback: CallbackQuery):
#     await callback.message.delete()
#     await callback.message.answer("Btn 1 tugmasi bpsildi" , reply_markup=reply_button())
#
#
# @dp.message(F.text == "btn2")
# async def btn2_handler(message: Message):
#     await message.answer("Btn2 reply tugma bosildi")
#
# @dp.message(F.contact)
# async def contact_handler(message : Message):
#     phone_number = message.contact.phone_number
#     await message.answer(f"{phone_number}")
#
# @dp.message(F.location)
# async def location_handler(message : Message):
#     latitude = message.location.latitude
#     longitude = message.location.longitude
#     await message.answer(f"{latitude},{longitude}")

