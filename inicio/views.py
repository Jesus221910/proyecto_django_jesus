from django.http import HttpResponse

def index(request):
    return HttpResponse("Hola, mi nombre es Jesús Reinaldo Rejas Leon")