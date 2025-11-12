from django.contrib import admin

from .models import Answer, Question


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ["id", "text", "created_at"]
    list_filter = ["created_at"]
    search_fields = ["text"]
    readonly_fields = ["created_at"]


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ["id", "question", "user_id", "created_at"]
    list_filter = ["created_at", "question"]
    search_fields = ["text", "user_id"]
    readonly_fields = ["created_at"]
