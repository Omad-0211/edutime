from aiogram import types, F
from aiogram.filters import Command

from loader import dp, bot
from utils.env import config
from utils.texts import texts
from utils.buttons import get_subscription_keyboard, get_voting_keyboard
from services.services import db

async def check_subscription(user_id: int) -> bool:
    try:
        member = await bot.get_chat_member(config.CHANNEL_USERNAME, user_id)
        return member.status in ['member', 'administrator', 'creator']
    except Exception:
        return False

# ==================== START COMMAND ====================
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    user_id = message.from_user.id
    full_name = message.from_user.full_name
    
    is_subscribed = await check_subscription(user_id)
    
    if not is_subscribed:
        await message.answer(
            texts.START.format(channel=config.CHANNEL_USERNAME),
            reply_markup=get_subscription_keyboard(),
            parse_mode="HTML"
        )
        return
    
    await db.update_subscription(user_id, full_name)
    await show_voting_page(message, user_id)

# ==================== SUBSCRIPTION CHECK ====================
@dp.callback_query(F.data == "check_subscription")
async def check_subscription_callback(call: types.CallbackQuery):
    user_id = call.from_user.id
    full_name = call.from_user.full_name
    
    is_subscribed = await check_subscription(user_id)
    
    if is_subscribed:
        await db.update_subscription(user_id, full_name)
        await call.message.edit_text(
            texts.SUBSCRIPTION_CHECK_SUCCESS,
            parse_mode="HTML"
        )
        await show_voting_page(call.message, user_id)
    else:
        await call.answer(texts.SUBSCRIPTION_CHECK_FAIL, show_alert=True)

# ==================== PAGINATION ====================
@dp.callback_query(F.data.startswith("page_"))
async def process_page(call: types.CallbackQuery):
    page = int(call.data.split("_")[1])
    user_id = call.from_user.id
    await call.answer()
    
    schools = await db.get_schools(page)
    total_schools = await db.get_schools_count()
    total_pages = (total_schools + 19) // 20
    
    await call.message.edit_reply_markup(
        reply_markup=get_voting_keyboard(schools, page, total_pages)
    )

# ==================== VOTING ====================
@dp.callback_query(F.data.startswith("vote_"))
async def process_vote(call: types.CallbackQuery):
    user_id = call.from_user.id
    school_id = int(call.data.split("_")[1])
    
    if not await check_subscription(user_id):
        await call.answer("❌ Kanalga obuna bo'lmagansiz!", show_alert=True)
        return
    
    if await db.has_user_voted(user_id):
        await call.answer("❌ Siz allaqachon ovoz bergansiz!", show_alert=True)
        return
    
    await db.register_vote(user_id, school_id)
    school = await db.get_school_by_id(school_id)
    
    await call.answer(f"✅ {school[1]} maktabiga ovozingiz qabul qilindi!", show_alert=True)
    
    await call.message.edit_text(
        texts.VOTE_SUCCESS.format(school_name=school[1], votes=school[2]),
        parse_mode="HTML"
    )

# ==================== RESULTS COMMAND ====================
@dp.message(Command("results"))
async def cmd_results(message: types.Message):
    results = await db.get_voting_results()
    total_votes = await db.get_total_votes()
    
    if not results:
        await message.answer("❌ Hali hech qanday ovoz berilmagan.")
        return
    
    result_text = ""
    for i, school in enumerate(results[:10], 1):
        medal = ""
        if i == 1: medal = "🥇"
        elif i == 2: medal = "🥈" 
        elif i == 3: medal = "🥉"
        
        result_text += f"{medal} {i}. {school[1]}\n   📊 {school[2]} ovoz\n\n"
    
    await message.answer(
        texts.RESULTS.format(results=result_text, total_votes=total_votes, end_date=config.VOTING_END_DATE),
        parse_mode="HTML"
    )

# ==================== MY VOTE COMMAND ====================
@dp.message(Command("myvote"))
async def cmd_myvote(message: types.Message):
    user_id = message.from_user.id
    
    if not await db.has_user_voted(user_id):
        await message.answer("❌ Siz hali ovoz bermagansiz. /start buyrug'i orqali ovoz bering.")
        return
    
    user_vote = await db.get_user_vote(user_id)
    if user_vote and user_vote[0]:
        await message.answer(
            f"✅ <b>Sizning ovozingiz:</b>\n\n"
            f"🏫 Maktab: <b>{user_vote[1]}</b>\n"
            f"📊 Natijalarni /results buyrug'i orqali ko'ring.",
            parse_mode="HTML"
        )

# ==================== ADMIN STATS COMMAND ====================
@dp.message(Command("admin_stats"))
async def cmd_admin_stats(message: types.Message):
    if message.from_user.id != config.ADMIN_ID:
        await message.answer("❌ Sizda bu buyruqni bajarish huquqi yo'q.")
        return
    
    total_votes = await db.get_total_votes()
    total_schools = await db.get_schools_count()
    results = await db.get_voting_results()
    
    top_schools = ""
    for i, school in enumerate(results[:5], 1):
        top_schools += f"{i}. {school[1]} - {school[2]} ovoz\n"
    
    await message.answer(
        texts.ADMIN_STATS.format(
            total_votes=total_votes,
            total_schools=total_schools,
            top_schools=top_schools
        ),
        parse_mode="HTML"
    )

# ==================== HELP COMMAND ====================
@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer(
        texts.HELP.format(end_date=config.VOTING_END_DATE),
        parse_mode="HTML"
    )

# ==================== VOTING PAGE FUNCTION ====================
async def show_voting_page(message: types.Message, user_id: int, page: int = 0):
    if await db.has_user_voted(user_id):
        user_vote = await db.get_user_vote(user_id)
        if user_vote and user_vote[0]:
            await message.answer(
                texts.ALREADY_VOTED.format(school_name=user_vote[1]),
                parse_mode="HTML"
            )
        return
    
    schools = await db.get_schools(page)
    total_schools = await db.get_schools_count()
    total_pages = (total_schools + 19) // 20
    
    if not schools:
        await message.answer("❌ Maktablar ro'yxati topilmadi.")
        return
    
    await message.answer(
        texts.VOTING_PAGE.format(
            current_page=page + 1,
            total_pages=total_pages,
            end_date=config.VOTING_END_DATE
        ),
        reply_markup=get_voting_keyboard(schools, page, total_pages),
        parse_mode="HTML"
    )
    
    