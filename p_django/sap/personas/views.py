from django.forms import modelform_factory
from django.shortcuts import render, redirect

from personas.models import Persona


# Create your views here.
def detallePersona(request, id):
    persona = Persona.objects.get(pk=id)
    return render(request, 'personas/detalle.html', {'info_personas': persona})


PersonaForm =modelform_factory(Persona, exclude=[])


def nuevaPersona(request): #creacion de objetos
    if request.method == 'POST': #fase 2, validacion de formulario lleno
        formaPersona = PersonaForm(request.POST) #guarda lo que el usuario lleno (variable llena)
        if formaPersona.is_valid(): #valida info
            formaPersona.save() #guarda info validada
            return redirect('inicio') #redirige

        else:
            return render(request,'personas/nuevo.html',{'formulario':formaPersona})


    else: #fase 1, solicitud de formulario vacio
        formaPersona = PersonaForm() #(variable vacia)
        return render(request, 'personas/nuevo.html', {'formulario': formaPersona})

def eliminarPersona(request, id):
    persona = Persona.objects.get(pk=id)
    if persona:
        persona.delete()
        return redirect('inicio')