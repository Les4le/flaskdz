from django.db import models

# Create your models here.
import math
from django.db import models


class Article(models.Model):
    title = models.CharField("Назва статті", max_length=255)
    author = models.CharField("Автор статті", max_length=150)
    character_count = models.PositiveIntegerField(
        "Кількість знаків", default=0)
    publication = models.CharField("Видання або сайт", max_length=200)
    summary = models.TextField("Короткий опис", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Стаття"
        verbose_name_plural = "Статті"

    def get_estimated_reading_time_minutes(self) -> int:
        return max(1, math.ceil(self.character_count / 1500))

    def is_long_read(self, threshold: int = 10000) -> bool:
        return self.character_count >= threshold

    def __str__(self) -> str:
        return f"{self.title} ({self.author})"
