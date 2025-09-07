from django.urls import path

from . import views

urlpatterns = [
    path('signup/',views.signup,name="signup"),
    path('signin/',views.login_view,name="login"),
    path('signout/',views.logout_view,name="logout"),
    # path('signout',views.logout,name="logout"),
    path('',views.students,name="home"),
    path('update/<int:id>',views.update,name="update"),
    path('update/updaterecord/<int:id>',views.updaterecord,name="updaterecord"),
    path('delete/<int:id>',views.delete,name='delete'),
    path('add/',views.add,name='add'),
    path('add/addrecord/',views.addrecord,name='addrecord'),

]