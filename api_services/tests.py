import os
import django
from django.test import TestCase
import uuid

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from .models import Question, Answer


class QuestionModelTest(TestCase):
    def test_create_question(self):
        question = Question.objects.create(text="Тестовый вопрос")
        self.assertEqual(question.text, "Тестовый вопрос")


class AnswerModelTest(TestCase):
    def setUp(self):
        self.question = Question.objects.create(text="Тестовый вопрос")

    def test_create_answer(self):
        user_id = uuid.uuid4()
        answer = Answer.objects.create(
            question=self.question,
            user_id=user_id,
            text="Тестовый ответ"
        )
        self.assertEqual(answer.question, self.question)
