from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from utils.env import config

def get_subscription_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="📢 Kanalga obuna bo'lish", 
            url=f"https://t.me/{config.CHANNEL_USERNAME[1:]}"
        )],
        [InlineKeyboardButton(
            text="✅ Obunani tekshirish", 
            callback_data="check_subscription"
        )]
    ])

def get_voting_keyboard(schools, current_page=0, total_pages=1):
    # InlineKeyboardMarkup yaratish
    keyboard = InlineKeyboardMarkup(inline_keyboard=[])
    
    # Maktablar tugmalari - 2 ta qatorda
    row = []
    for i, school in enumerate(schools):
        button = InlineKeyboardButton(
            text=f"🏫 {school[1]} ({school[2]} ovoz)",
            callback_data=f"vote_{school[0]}"
        )
        row.append(button)
        
        # Har 2 ta tugmadan keyin yangi qator
        if len(row) == 2 or i == len(schools) - 1:
            keyboard.inline_keyboard.append(row)
            row = []
    
    # Sahifalash tugmalari
    navigation_buttons = []
    if current_page > 0:
        navigation_buttons.append(InlineKeyboardButton(
            text="⬅️ Oldingi", 
            callback_data=f"page_{current_page-1}"
        ))
    
    if current_page < total_pages - 1:
        navigation_buttons.append(InlineKeyboardButton(
            text="Keyingi ➡️", 
            callback_data=f"page_{current_page+1}"
        ))
    
    if navigation_buttons:
        keyboard.inline_keyboard.append(navigation_buttons)
    
    return keyboard