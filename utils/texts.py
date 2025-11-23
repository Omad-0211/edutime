class Texts:
    START = """🎓 <b>EDUTIME O'quv Markazi Voting Botiga Xush Kelibsiz!</b>

Botdan foydalanish uchun avval kanalimizga obuna bo'ling:
{channel}

Obuna bo'lgach, <b>«✅ Obunani tekshirish»</b> tugmasini bosing."""

    SUBSCRIPTION_CHECK_SUCCESS = """✅ <b>Obuna muvaffaqiyatli tekshirildi!</b>

Endi quyidagi maktablardan biriga ovoz berishingiz mumkin."""

    SUBSCRIPTION_CHECK_FAIL = "❌ Hali kanalga obuna bo'lmagansiz! Iltimos, obuna bo'ling va qayta tekshiring."

    VOTING_PAGE = """🏫 <b>Maktablarni Tanlang (Sahifa {current_page}/{total_pages})</b>

Quyidagi maktablardan biriga ovoz bering:
• Har bir foydalanuvchi faqat 1 marta ovoz beradi
• Ovoz berish muddati: {end_date}
• G'olib maktab 50% chegirma yutib oladi!"""

    ALREADY_VOTED = """✅ <b>Siz allaqachon ovoz bergansiz!</b>

🏫 Sizning ovozingiz: <b>{school_name}</b>
📊 Jarayondagi ovozlar sonini /results buyrug'i orqali ko'rishingiz mumkin."""

    VOTE_SUCCESS = """🎉 <b>Rahmat! Ovozingiz qabul qilindi.</b>

🏫 Sizning ovozingiz: <b>{school_name}</b>
📊 Jami ovozlar: <b>{votes}</b>

Natijalarni /results buyrug'i orqali kuzatib boring."""

    RESULTS = """🏆 <b>Hozirgi Natijalar:</b>

{results}

📈 <b>Jami ovozlar:</b> {total_votes}
⏰ <b>Ovoz berish tugashi:</b> {end_date}"""

    ADMIN_STATS = """📊 <b>Admin Statistikasi</b>

👥 Jami ovozlar: <b>{total_votes}</b>
🏫 Jami maktablar: <b>{total_schools}</b>

🏆 <b>TOP 5 Maktab:</b>
{top_schools}"""

    HELP = """🤖 <b>Bot Buyruqlari:</b>

/start - Botni ishga tushirish
/results - Ovoz berish natijalari
/myvote - Mening ovozim
/help - Yordam

📋 <b>Qoidalar:</b>
• Har bir foydalanuvchi faqat 1 marta ovoz beradi
• Ovoz berish muddati: {end_date}
• G'olib maktab 50% chegirma yutib oladi

📞 <b>Aloqa:</b>
Agar muammo bo'lsa, admin bilan bog'laning."""

texts = Texts()