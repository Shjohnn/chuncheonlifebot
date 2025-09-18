from django.db import models


class Users(models.Model):
    id = models.AutoField(primary_key=True)
    full_name = models.CharField(verbose_name="Ism", max_length=100)
    username = models.CharField(verbose_name="Username", max_length=100, null=True)
    telegram_id = models.CharField(verbose_name="Telegram ID", unique=True, default=1)
    is_donater= models.BooleanField(verbose_name="Is donater ?", default=False)
    def __str__(self):

        return f"{self.full_name} - {self.telegram_id} - {self.id} "


class Donates(models.Model):
    user = models.ForeignKey("main.Users", on_delete=models.CASCADE)
    amount = models.IntegerField(default=0)
    date = models.DateTimeField(auto_now_add=True)
    image_url = models.CharField(max_length=500, null=True, blank=True)  # faqat file_id saqlanadi

    class Meta:
        db_table = "donates"


class Locations(models.Model):
    nomi= models.CharField(max_length=100)
    url= models.URLField(max_length=500)
    location_image=models.CharField(max_length=500, null=True, blank=True)
    class Meta:
        db_table = "locations"