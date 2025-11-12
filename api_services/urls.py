from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register(r"questions", views.QuestionViewsSet, basename="question")
router.register(r"answers", views.AnswerViewSet, basename="answer")

urlpatterns = [
    path("", include(router.urls)),
]
