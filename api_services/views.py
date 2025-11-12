from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Question, Answer
from .serializers import QuestionSerializer, AnswerSerializer


class QuestionListCreateAPIView(APIView):
    """GET/POST для вопросов"""

    def get(self, request):
        """GET /questions/ - список всех вопросов"""
        questions = Question.objects.all()
        serializer = QuestionSerializer(questions, many=True)
        return Response(serializer.data)

    def post(self, request):
        """POST /questions/ - создать новый вопрос"""
        serializer = QuestionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class QuestionDetailAPIView(APIView):
    """GET/DELETE для конкретного вопроса"""

    def get(self, request, question_id):
        """GET /questions/{id}/ - получить вопрос и все ответы на него"""
        question = get_object_or_404(Question, id=question_id)
        serializer = QuestionSerializer(question)
        return Response(serializer.data)

    def delete(self, request, question_id):
        """DELETE /questions/{id}/ - удалить вопрос (вместе с ответами)"""
        question = get_object_or_404(Question, id=question_id)
        question.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class AnswerCreateAPIView(APIView):
    """POST для создания ответа к вопросу"""

    def post(self, request, question_id):
        """POST /questions/{id}/answers/ - добавить ответ к вопросу"""
        question = get_object_or_404(Question, id=question_id)
        serializer = AnswerSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(question=question)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AnswerDetailAPIView(APIView):
    """GET/DELETE для конкретного ответа"""

    def get(self, request, answer_id):
        """GET /answers/{id}/ - получить конкретный ответ"""
        answer = get_object_or_404(Answer, id=answer_id)
        serializer = AnswerSerializer(answer)
        return Response(serializer.data)

    def delete(self, request, answer_id):
        """DELETE /answers/{id}/ - удалить ответ"""
        answer = get_object_or_404(Answer, id=answer_id)
        answer.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
