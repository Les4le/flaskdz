from django.shortcuts import get_object_or_404, render
from .models import Movie
from django.db import models
from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import Article


def article_list(request):
    articles = Article.objects.all()
    return render(request, "articles/article_list.html", {"articles": articles})


class Actor(models.Model):
    full_name = models.CharField("П.І.Б.", max_length=200)

    class Meta:
        verbose_name = "Актор"
        verbose_name_plural = "Актори"

    def __str__(self) -> str:
        return self.full_name


class Movie(models.Model):
    title = models.CharField("Назва фільму", max_length=255)
    genre = models.CharField("Жанр", max_length=150)
    director = models.CharField("Режисер", max_length=150)
    release_year = models.PositiveIntegerField("Рік випуску")
    duration_minutes = models.PositiveIntegerField("Тривалість (хв)")
    studio = models.CharField("Студія", max_length=200)
    actors = models.ManyToManyField(
        Actor,
        through="MovieCast",
        related_name="movies",
        verbose_name="Актори",
    )

    class Meta:
        ordering = ["-release_year", "title"]
        verbose_name = "Фільм"
        verbose_name_plural = "Фільми"

    def get_formatted_duration(self) -> str:
        hours, minutes = divmod(self.duration_minutes, 60)
        return f"{hours} год {minutes} хв" if hours > 0 else f"{minutes} хв"

    def __str__(self) -> str:
        return f"{self.title} ({self.release_year})"


class MovieCast(models.Model):
    movie = models.ForeignKey(
        Movie, on_delete=models.CASCADE, related_name="cast_members")
    actor = models.ForeignKey(
        Actor, on_delete=models.CASCADE, related_name="roles")
    role = models.CharField("Роль", max_length=200)

    class Meta:
        verbose_name = "Участь у фільмі"
        verbose_name_plural = "Актори у фільмі"

    def __str__(self) -> str:
        return f"{self.actor.full_name} — {self.role}"


def movie_detail(request, pk: int):
    movie = get_object_or_404(
        Movie.objects.prefetch_related("cast_members__actor"),
        pk=pk,
    )
    return render(request, "movies/movie_detail.html", {"movie": movie})
