from rest_framework import serializers
from .models import Question, Answer

class AnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = ["id", "question", "user_id", "text", "created_at"]
        read_only_fields = ['id', 'created_at', 'question']

    def validate_question(self, value):
        """Проверка, что вопрос существует"""
        if not value:
            raise serializers.ValidationError("Question is required")
        return value


class QuestionSerializer(serializers.ModelSerializer):
    answers = AnswerSerializer(many=True, read_only=True)
    answers_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Question
        fields = ["id", "text", "created_at", "answers", "answers_count"]
        read_only_fields = ["id", "created_at", "answers_count"]
