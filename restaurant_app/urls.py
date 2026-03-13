from django.urls import path
from . import views

urlpatterns = [
    path('',                          views.home_view,          name='home'),
    path('auth/',                     views.auth_view,          name='auth'),
    path('about/',                    views.about_view,         name='about'),
    path('menu/',                     views.menu_view,          name='menu'),
    path('reservation/<int:food_id>/',views.reservation_view,   name='reservation'),
    path('api/create-reservation/',   views.create_reservation, name='create_reservation'),
    path('logout/',                   views.logout_view,        name='logout'),
]
