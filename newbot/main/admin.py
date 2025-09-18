from django.contrib import admin
from .models import *
from environs import Env
from django.utils.html import format_html

# environs kutubxonasidan foydalanish
env = Env()
env.read_env()

# .env fayl ichidan quyidagilarni o'qiymiz
BOT_TOKEN = env.str("BOT_TOKEN")  # Bot toekn
@admin.register(Users)
class UsersAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "username", "telegram_id", "is_donater")
    list_filter = ("is_donater",)
    search_fields = ("full_name", "username", "telegram_id")
    list_editable = ("is_donater",)  # 🔹 admin paneldan checkbox orqali belgilash)

@admin.register(Donates)
class DonatesAdmin(admin.ModelAdmin):
    list_display = ("user", "amount", "date","image_preview" )

    def image_preview(self, obj):
        if obj.image_url:
            url = f"https://api.telegram.org/file/bot<{BOT_TOKEN}>/{obj.image_url}"
            return format_html("<img src='{}' width='100' />", url)
        return "-"

@admin.register(Locations)
class LocationsAdmin(admin.ModelAdmin):
    list_display = ("nomi", "url" )