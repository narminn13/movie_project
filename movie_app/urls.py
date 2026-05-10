from django.urls import path
from . import views

urlpatterns = [
    path('', views.movie_list, name='movie_list'),

    path('movies/<int:id>/', views.movie_detail, name='movie_detail'),

    path('reviews/<int:id>/edit/', views.edit_review, name='edit_review'),
    path('reviews/<int:id>/delete/', views.delete_review, name='delete_review'),
]