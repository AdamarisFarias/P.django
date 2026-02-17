from django.shortcuts import render
from django.http import HttpResponse

from personas.models import Persona


# Create your views here.
def bienvenido(request):
    return HttpResponse("Hi work from Django")
def contacto(request):
    return HttpResponse("El administrador de contacto es: ")
def despedida(request):
    return HttpResponse("Bye work from Django")

def bienvenido(request):
    #mensajes = {'msg1' :'Valor mensaje 1', 'msg2' :'Valor mensaje 2', 'msg3' :'Valor mensaje 3'}
    #return render(request, "bienvenido.html", mensajes)
    no_personas = Persona.objects.count()
    personas = Persona.objects.all()
    return render(request, 'bienvenido.html', {'numero_personas': no_personas, 'lista_personas': personas})