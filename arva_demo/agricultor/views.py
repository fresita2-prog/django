from django.shortcuts import render
def hola_isabella(request):
    # render busca el archivo HTML y lo envía al navegador
    return render(request, 'agricultor/dashboard.html')