from django.db import models


class Question(models.Model):
    """Модель для хранения информации о Вопросе"""

    text = models.TextField(
        verbose_name="текст вопроса", help_text="введите текст вопроса"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Вопрос"
        verbose_name_plural = "Вопросы"
        ordering = ["-created_at"]

    def __str__(self):
        return self.text[:50]


class Answer(models.Model):
    """Модель для хранения информации об Ответе на вопрос"""

    question_id = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="answers",
        verbose_name="вопрос",
    )
    user_id = models.UUIDField(verbose_name="идентификатор пользователя")
    text = models.TextField(verbose_name="текст ответа")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Ответ на вопрос"
        verbose_name_plural = "ответы на вопросы"
        ordering = ["-created_at"]

    def __str__(self):
        return f"ответ от {self.user_id} на вопрос {self.question_id.id}"
