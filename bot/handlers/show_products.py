from aiogram import F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery, InputMediaPhoto

from bot.buttons.inline import pagination
from bot.dispatcher import dp
from db.modules import Product


@dp.message(Command("products"))
async def product_show(message: Message):
    products = Product().get_data()
    page = 0
    current_product = products[page]
    markup = pagination(page , len(products))
    await message.answer_photo(photo=current_product.photo , caption=current_product.title , reply_markup=markup)

@dp.callback_query(F.data.startswith("page_"))
async def page_handler(callback : CallbackQuery):
    products = Product().get_data()
    page = int(callback.data.split("_")[1])
    current_product = products[page]
    markup = pagination(page , len(products))
    await callback.message.edit_media(media=InputMediaPhoto(media=current_product.photo , caption=current_product.title), reply_markup=markup)






