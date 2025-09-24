

from django.urls import path 

from .views import divide_view 

 

urlpatterns = [ 

    path('divide/', divide_view,name='divide_view'), 

] 