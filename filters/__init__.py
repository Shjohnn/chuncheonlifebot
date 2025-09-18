from aiogram import Dispatcher

from loader import dp
from .admins import AdminFilter
from .group import IsGroup
from .privateChat import IsPrivateChat


if __name__ == "filters":
    dp.filters_factory.bind(AdminFilter)
    dp.filters_factory.bind(IsPrivateChat)
    dp.filters_factory.bind(IsGroup)

