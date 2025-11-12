from django.urls import path
from . import views

urlpatterns = [
    # Questions
    path('', views.QuestionListCreateAPIView.as_view(), name='question-list'),
    path('<int:question_id>/', views.QuestionDetailAPIView.as_view(), name='question-detail'),

    # Answers
    path('<int:question_id>/answers/', views.AnswerCreateAPIView.as_view(), name='answer-create'),
    path('answers/<int:answer_id>/', views.AnswerDetailAPIView.as_view(), name='answer-detail'),
]
