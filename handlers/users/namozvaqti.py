import aiohttp
from aiogram import types
from loader import dp

@dp.message_handler(text="Namoz vaqtlari")
async def prayer_times_handler(message: types.Message):
    city = "Chuncheon"
    country = "South Korea"
    method = 2  # Muslim World League

    url = f"http://api.aladhan.com/v1/timingsByCity?city={city}&country={country}&method={method}"

    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            if resp.status != 200:
                return await message.answer("Namoz vaqtlarini olishda xatolik yuz berdi, iltimos keyinroq urinib ko‘ring.")
            data = await resp.json()

    timings = data.get("data", {}).get("timings", {})
    if not timings:
        return await message.answer("Namoz vaqtlarini topib bo‘lmadi.")

    text = (
        f"🕌 Namoz vaqtlari — {city}, {country}:\n\n"
        f"🌅 Fajr: {timings.get('Fajr')}\n"
        f"🌤 Dhuhr: {timings.get('Dhuhr')}\n"
        f"🌥 Asr: {timings.get('Asr')}\n"
        f"🌇 Maghrib: {timings.get('Maghrib')}\n"
        f"🌙 Isha: {timings.get('Isha')}\n"
    )

    await message.answer(text)
