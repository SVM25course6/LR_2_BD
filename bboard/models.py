from django.db import models
from django.contrib.auth.models import User
from .validators import validate_no_spam
from django.core.exceptions import ValidationError


class Rubric(models.Model):
    name = models.CharField(max_length=20, db_index=True, verbose_name='Название')

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('bboard:rubric_detail', kwargs={'pk': self.pk})

    class Meta:
        verbose_name = 'Рубрика'
        verbose_name_plural = 'Рубрики'
        ordering = ['name']


class Tag(models.Model):
    name = models.CharField(max_length=30, unique=True, verbose_name='Тег')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'
        ordering = ['name']


class Bb(models.Model):
    title = models.CharField(max_length=50, verbose_name='Товар')
    content = models.TextField(verbose_name='Описание')
    price = models.FloatField(verbose_name='Цена')
    published = models.DateTimeField(auto_now_add=True, db_index=True, verbose_name='Опубликовано')
    rubric = models.ForeignKey('Rubric', null=True, on_delete=models.PROTECT, verbose_name='Рубрика')
    tags = models.ManyToManyField(Tag, blank=True, verbose_name='Теги')

    def get_absolute_url(self):
        return reverse('bboard:bb_detail', kwargs={'pk': self.pk})

    def is_new(self):
        from django.utils import timezone
        return (timezone.now() - self.published).days < 7

    def __str__(self):
        return self.title

    content = models.TextField(
        verbose_name='Описание',
        validators=[validate_no_spam]
    )

    def clean(self):
        super().clean()
        if self.price < 0:
            raise ValidationError({'price': 'Цена не может быть отрицательной.'})
        if len(self.title) < 3:
            raise ValidationError({'title': 'Название должно содержать не менее 3 символов.'})

    class Meta:
        verbose_name = 'Объявление'
        verbose_name_plural = 'Объявления'
        ordering = ['-published']


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name='Пользователь')
    phone = models.CharField(max_length=20, blank=True, verbose_name='Телефон')

    def __str__(self):
        return f'Профиль пользователя {self.user.username}'

    class Meta:
        verbose_name = 'Профиль'
        verbose_name_plural = 'Профили'
        ordering = ['user__username']