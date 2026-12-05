from django.contrib import admin

from . import models

class MovieAdmin(admin.ModelAdmin):
    list_display = ['title','fare','remaning_seat']

admin.site.register(models.Movie,MovieAdmin)