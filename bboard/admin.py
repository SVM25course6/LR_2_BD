from django.contrib import admin
from .models import Bb, Rubric  # Импортируем обе модели

class BbAdmin(admin.ModelAdmin):
    list_display = ('title', 'content', 'price', 'published', 'rubric')
    list_display_links = ('title', 'content')
    search_fields = ('title', 'content')

# Регистрируем модели
admin.site.register(Bb, BbAdmin)
admin.site.register(Rubric)