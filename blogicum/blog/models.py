from django.contrib.auth import get_user_model
from django.db import models
from django.utils import timezone

MAX_LENGTH = 256


User = get_user_model()


class AbstractionModel(models.Model):
    is_published = models.BooleanField(
        default=True,
        null=False,
        blank=False,
        verbose_name="Опубликовано",
        help_text="Снимите галочку, чтобы скрыть публикацию.",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Добавлено"
    )

    class Meta:
        abstract = True


class Post(AbstractionModel):
    title = models.CharField(
        max_length=MAX_LENGTH,
        null=False, blank=False,
        verbose_name="Заголовок"
    )
    text = models.TextField(null=False, blank=False, verbose_name="Текст")
    pub_date = models.DateTimeField(
        default=timezone.now,
        verbose_name="Дата и время публикации",
        help_text=(
            "Если установить дату и время в будущем — "
            "можно делать отложенные публикации."
        ),
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=False,
        blank=False,
        verbose_name="Автор публикации",
    )
    location = models.ForeignKey(
        "Location",
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        verbose_name="Местоположение",
    )
    category = models.ForeignKey(
        "Category",
        on_delete=models.SET_NULL,
        null=True,
        verbose_name="Категория"
    )

    class Meta:
        verbose_name = "публикация"
        verbose_name_plural = "Публикации"
        ordering = ("-pub_date",)

    def __str__(self):
        return self.title


class Category(AbstractionModel):
    title = models.CharField(
        max_length=MAX_LENGTH,
        null=False,
        blank=False,
        verbose_name="Заголовок"
    )
    description = models.TextField(
        null=False,
        blank=False,
        verbose_name="Описание"
    )
    slug = models.SlugField(
        unique=True,
        null=False,
        blank=False,
        verbose_name="Идентификатор",
        help_text=(
            "Идентификатор страницы для URL; разрешены "
            "символы латиницы, цифры, дефис и подчёркивание."
        ),
    )

    class Meta(AbstractionModel.Meta):
        verbose_name = "категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.title


class Location(AbstractionModel):
    name = models.CharField(
        max_length=MAX_LENGTH,
        null=False,
        blank=False,
        verbose_name="Название места"
    )

    class Meta(AbstractionModel.Meta):
        verbose_name = "местоположение"
        verbose_name_plural = "Местоположения"

    def __str__(self):
        return self.name
