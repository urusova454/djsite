from xml.dom import NotFoundErr

from django.http import HttpResponse, HttpResponseNotFound, Http404
from django.shortcuts import redirect

def index(request):
    return HttpResponse("Страница приложения women")

def categories(request,catid):
    print(request.GET)
    return HttpResponse(f"<h1>Приложение категории</h1>{ catid }")

def archive(request, year):
    print(type(year))
    if int(year) < 1990:
        return redirect('home')
    return HttpResponse(f"<h1>Архив по годам</h1>{ year }")

def pageNotFound(request, exception):
    return HttpResponseNotFound('<h1>Страница не найдена</h1>')