from django.contrib import admin
from django.urls import path
from django.http import JsonResponse
from aiogram import types
from loader import dp

async def telegram_webhook(request):
    if request.method == "POST":
        update = types.Update(**request.json())
        await dp.process_update(update)
        return JsonResponse({"ok": True})
    return JsonResponse({"ok": False})

urlpatterns = [
    path('', admin.site.urls),
    path("webhook/<str:token>", telegram_webhook),  # webhook endpoint
]
