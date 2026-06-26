from aiogram.types import KeyboardButton, KeyboardButtonPollType
from aiogram.utils.keyboard import ReplyKeyboardBuilder

from aiogram.utils.i18n import gettext as _

def reply_button():
    rkb = ReplyKeyboardBuilder()
    rkb.add(*[
        KeyboardButton(text="btn1"),
        KeyboardButton(text="Register 👤️️️️️️"),
        KeyboardButton(text="poll" , request_poll=KeyboardButtonPollType()),
        KeyboardButton(text="location" , request_location=True),
        KeyboardButton(text="Phone" , request_contact=True),
    ])
    rkb.adjust(3 , 2)
    return rkb.as_markup(resize_keyboard=True)



def contact_button():
    rkb = ReplyKeyboardBuilder()
    rkb.add(*[
        KeyboardButton(text="Phone" , request_contact=True),

    ])
    rkb.adjust(1)
    return rkb.as_markup(resize_keyboard=True)


def location_button():
    rkb = ReplyKeyboardBuilder()
    rkb.add(*[
        KeyboardButton(text="Location" , request_location=True),

    ])
    rkb.adjust(1)
    return rkb.as_markup(resize_keyboard=True)

def menu_btn():
    rkb = ReplyKeyboardBuilder()
    rkb.add(*[
        KeyboardButton(text=_("Change language"))
    ])
    rkb.adjust(1)
    return rkb.as_markup(resize_keyboard=True)

def lang_btn():
    rkb = ReplyKeyboardBuilder()
    rkb.add(*[
        KeyboardButton(text="Uzbek"),
        KeyboardButton(text="English"),
        KeyboardButton(text="Russian")
    ])
    rkb.adjust(3)
    return rkb.as_markup(resize_keyboard=True)