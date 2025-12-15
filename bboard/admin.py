# bboard/admin.py

from django.contrib import admin
from .models import Bb, Rubric, Profile, Tag


@admin.register(Rubric)
class RubricAdmin(admin.ModelAdmin):
    list_display = ('name',)


@admin.register(Bb)
class BbAdmin(admin.ModelAdmin):
    list_display = ('title', 'rubric', 'price', 'published')
    list_filter = ('rubric', 'published')
    search_fields = ('title', 'content')
    filter_horizontal = ('tags',)  # ← красивый виджет для ManyToMany


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone')
    search_fields = ('user__username', 'phone')


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)