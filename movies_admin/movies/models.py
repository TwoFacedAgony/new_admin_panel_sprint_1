import uuid

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _


class UUIDMixin(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    class Meta:
        abstract = True


class TimeStampedMixin(models.Model):
    created = models.DateTimeField(_('created'), auto_now_add=True, blank=True)
    modified = models.DateTimeField(_('modified'), auto_now=True, blank=True)

    class Meta:
        abstract = True


class Genre(UUIDMixin, TimeStampedMixin):
    name = models.TextField(_('name'))
    description = models.TextField(_('description'), blank=True, default='')

    class Meta:
        db_table = 'content"."genre'
        verbose_name = _('genre')
        verbose_name_plural = _('genres')
        ordering = ['name']

    def __str__(self):
        return self.name


class Person(UUIDMixin, TimeStampedMixin):
    full_name = models.TextField(_('full name'))

    class Meta:
        db_table = 'content"."person'
        verbose_name = _('person')
        verbose_name_plural = _('persons')
        ordering = ['full_name']

    def __str__(self):
        return self.full_name


class FilmWork(UUIDMixin, TimeStampedMixin):
    class Type(models.TextChoices):
        MOVIE = 'movie', _('movie')
        TV_SHOW = 'tv_show', _('tv show')

    title = models.TextField(_('title'))
    description = models.TextField(_('description'), blank=True, default='')
    creation_date = models.DateField(
        _('creation date'),
        blank=True,
        null=True,
    )
    rating = models.FloatField(
        _('rating'),
        blank=True,
        null=True,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
    )
    type = models.TextField(_('type'), choices=Type.choices)
    genres = models.ManyToManyField(Genre, through='GenreFilmWork')
    persons = models.ManyToManyField(Person, through='PersonFilmWork')

    class Meta:
        db_table = 'content"."film_work'
        verbose_name = _('film work')
        verbose_name_plural = _('film works')
        ordering = ['title']
        indexes = [
            models.Index(
                fields=['creation_date'],
                name='film_work_creation_date_idx',
            ),
        ]

    def __str__(self):
        return self.title


class GenreFilmWork(UUIDMixin):
    film_work = models.ForeignKey(
        FilmWork,
        on_delete=models.CASCADE,
        db_index=False,
    )
    genre = models.ForeignKey(
        Genre,
        on_delete=models.CASCADE,
        db_index=False,
    )
    created = models.DateTimeField(_('created'), auto_now_add=True, blank=True)

    class Meta:
        db_table = 'content"."genre_film_work'
        verbose_name = _('genre film work')
        verbose_name_plural = _('genre film works')
        constraints = [
            models.UniqueConstraint(
                fields=['film_work', 'genre'],
                name='genre_film_work_film_work_id_genre_id_uniq',
            ),
        ]
        indexes = [
            models.Index(
                fields=['genre'],
                name='genre_film_work_genre_id_idx',
            ),
        ]


class PersonFilmWork(UUIDMixin):
    class Role(models.TextChoices):
        ACTOR = 'actor', _('actor')
        DIRECTOR = 'director', _('director')
        WRITER = 'writer', _('writer')

    film_work = models.ForeignKey(
        FilmWork,
        on_delete=models.CASCADE,
        db_index=False,
    )
    person = models.ForeignKey(
        Person,
        on_delete=models.CASCADE,
        db_index=False,
    )
    role = models.TextField(_('role'), choices=Role.choices)
    created = models.DateTimeField(_('created'), auto_now_add=True, blank=True)

    class Meta:
        db_table = 'content"."person_film_work'
        verbose_name = _('person film work')
        verbose_name_plural = _('person film works')
        constraints = [
            models.UniqueConstraint(
                fields=['film_work', 'person', 'role'],
                name='person_film_work_film_work_person_role_uniq',
            ),
        ]
        indexes = [
            models.Index(
                fields=['person'],
                name='person_film_work_person_id_idx',
            ),
        ]
