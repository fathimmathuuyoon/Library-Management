from django.urls import include, path
from rest_framework.routers import DefaultRouter

from new_app import views

router = DefaultRouter()
router.register("books", views.BookViewSet, basename="books")


urlpatterns = [
    path("", include(router.urls)),
]
