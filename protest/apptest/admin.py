from django.contrib import admin
from .models import identite

# Register your models here.
class styledb (admin.ModelAdmin):
    list_display = ('name','email','date_time','verify')
    list_filter = ('date_time', 'verify')
    search_fields = ('name','email')
admin.site.register(identite , styledb)
