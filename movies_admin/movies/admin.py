from django.contrib import admin
from django.utils.translation import gettext_lazy as _

from .models import FilmWork, Genre, GenreFilmWork, Person, PersonFilmWork


class GenreFilmWorkInline(admin.TabularInline):
    model = GenreFilmWork
    extra = 1
    autocomplete_fields = ['genre']
    verbose_name = _('genre')
    verbose_name_plural = _('genres')


class PersonFilmWorkInline(admin.TabularInline):
    model = PersonFilmWork
    extra = 1
    autocomplete_fields = ['person']
    verbose_name = _('person')
    verbose_name_plural = _('persons')


@admin.register(FilmWork)
class FilmWorkAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'type',
        'creation_date',
        'rating',
        'created',
        'modified',
    )
    list_filter = ('type', 'creation_date', 'genres')
    search_fields = ('title', 'description', 'id')
    ordering = ('title',)
    inlines = (GenreFilmWorkInline, PersonFilmWorkInline)


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name', 'created', 'modified')
    list_filter = ('created',)
    search_fields = ('name', 'description', 'id')
    ordering = ('name',)


@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'created', 'modified')
    list_filter = ('created',)
    search_fields = ('full_name', 'id')
    ordering = ('full_name',)
