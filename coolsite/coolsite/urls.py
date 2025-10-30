from pydoc import pager
from django.contrib import admin
from django.urls import path, include
from women.views import *

import women

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('women.urls')),

]
hendler404 = handler404 = pageNotFound