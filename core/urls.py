from django.urls import path
from . import views


urlpatterns = [
    path('hello/',views.HelloView.as_view(),name='index'),
    path('',views.HomePageView.as_view(),name = 'home'),
    path('book',views.BookListView.as_view(),name = 'list'),
]
