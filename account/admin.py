from django.contrib import admin
from account.models import Profile

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'user', 'birth_of_date' , 'photo')
    raw_id_fields = ('user',)
# Register your models here.
