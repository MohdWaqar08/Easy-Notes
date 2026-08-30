from . import views
from django.urls import path

urlpatterns = [
    path('',views.intro_page,name = "intro-page"),
    path('home-page/',views.ren_home,name='home-page'),
    path('login-page/',views.login_to_app,name='login-page'),
    path('register-page/',views.register_to_app,name='register-page'),
    path('logout/',views.logout_of_app,name='logout'),
    path('add-note/',views.create_note,name='add-note'),
    path('delete-note/<int:id>/',views.delete_note,name='delete-note'),
    path('update-note/<int:id>/',views.update_note,name='update-note'),
    path('search-note/',views.search_note,name='search-note'),
    path("grammar-correct/", views.grammar_correction, name="grammar_correction"),
]
