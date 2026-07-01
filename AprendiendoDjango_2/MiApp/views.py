from django.shortcuts import render, HttpResponse, redirect
from .grupos import grupos_mund, actualizar_resultados
from MiApp.models import Article
from django.db.models import Q
from django.shortcuts import render




# Create your views here.
#MVC = Modelo Vista Controlador ->Acciones (metodos)
#MVT = Modelo Vista Template    ->Acciones (metodos)
layout= """
<h1> Sitio Web con Django | Carlos Salazar
<hr/>
<ul>
    <li>
        <a href="/inicio">Inicio</a>
    </li>
    <li>
        <a href="/hola-mundo">Hola Mundo</a>
    </li>
    <li>
        <a href="/pagina">Pagina de Prueba</a>
    </li>
    <li>
        <a href="/contacto">Contacto...</a>
    </li>

</ul>
<hr/>
"""

def index(request):
    html="""<h1>Inicio</h1>
    <p> Años hasta el 2050:</p>
    <ul>
    """
    year=2026
    while year <= 2050:
        if year % 2==0:
            html += f"<li>{str(year)}</li>"
        year +=1
    html += "</ul>"

    nombre= "Carlos Salazar"
    grupos = grupos_mund()
    # Aquí defines los partidos jugados
    resultados = [
        # Grupo A
        ("México", "Sudáfrica", 2, 0),
        ("Corea del Sur", "República Checa", 2, 1),
        ("República Checa", "Sudáfrica", 1, 1),
        ("México", "Corea del Sur", 1, 0),
        ("México", "República Checa", 3, 0),
        ("Sudáfrica", "Corea del Sur", 1, 0),

        # Grupo B
        ("Canadá", "Bosnia y Herzegovina", 1, 1),
        ("Catar", "Suiza", 1, 1),
        ("Suiza", "Bosnia y Herzegovina", 4, 1),
        ("Canadá", "Catar", 6, 0),
        ("Suiza", "Canadá", 2, 1),
        ("Bosnia y Herzegovina", "Catar", 3, 1),

        # Grupo C
        ("Brasil", "Marruecos", 1, 1),
        ("Haití", "Escocia", 0, 1),
        ("Escocia", "Marruecos", 0, 1),
        ("Brasil", "Haití", 3, 0),
        ("Escocia", "Brasil", 0, 3),
        ("Marruecos", "Haití", 4, 2),

        # Grupo D
        ("Estados Unidos", "Paraguay", 4, 1),
        ("Australia", "Turquía", 2, 0),
        ("Estados Unidos", "Australia", 2, 0),
        ("Turquía", "Paraguay", 0, 1),
        ("Turquía", "Estados Unidos", 2, 3),
        ("Paraguay", "Australia", 0, 0),

        # Grupo E
        ("Alemania", "Curazao", 7, 1),
        ("Costa de Marfil", "Ecuador", 1, 0),
        ("Alemania", "Costa de Marfil", 2, 1),
        ("Ecuador", "Curazao", 0, 0),
        ("Costa de Marfil", "Curazao", 2, 0),
        ("Ecuador", "Alemania", 1, 2),

        # Grupo F
        ("Países Bajos", "Japón", 2, 2),
        ("Suecia", "Túnez", 5, 1),
        ("Países Bajos", "Suecia", 5, 1),
        ("Túnez", "Japón", 0, 4),
        ("Japón", "Suecia", 1, 1),
        ("Túnez", "Países Bajos", 1, 3),

        # Grupo G
        ("Bélgica", "Egipto", 1, 1),
        ("Irán", "Nueva Zelanda", 2, 2),
        ("Bélgica", "Irán", 0, 0),
        ("Nueva Zelanda", "Egipto", 1, 3),
        ("Egipto", "Irán", 1, 1),
        ("Nueva Zelanda", "Bélgica", 1, 5),

        # Grupo H
        ("España", "Cabo Verde", 0, 0),
        ("Arabia Saudita", "Uruguay", 1, 1),
        ("España", "Arabia Saudita", 4, 0),
        ("Uruguay", "Cabo Verde", 0, 0),
        ("España", "Uruguay", 1, 0),
        ("Arabia Saudita", "Cabo Verde", 0, 0),

        # Grupo I
        ("Francia", "Senegal", 3, 1),
        ("Irak", "Noruega", 1, 4),
        ("Francia", "Noruega", 4, 1),
        ("Senegal", "Irak", 5, 0),
        ("Noruega", "Senegal", 2, 2),
        ("Francia", "Irak", 4, 1),

        # Grupo J
        ("Argentina", "Argelia", 3, 0),
        ("Austria", "Jordania", 3, 1),
        ("Argentina", "Austria", 1, 1),
        ("Argelia", "Jordania", 0, 2),
        ("Argentina", "Jordania", 3, 1),
        ("Austria", "Argelia", 3, 3),

        # Grupo K
        ("Colombia", "Uzbekistán", 3, 1),
        ("Portugal", "RD Congo", 1, 1),
        ("Colombia", "Portugal", 0, 0),
        ("RD Congo", "Uzbekistán", 3, 1),
        ("Colombia", "RD Congo", 2, 2),
        ("Portugal", "Uzbekistán", 3, 0),

        # Grupo L
        ("Inglaterra", "Croacia", 4, 2),
        ("Ghana", "Panamá", 1, 0),
        ("Inglaterra", "Ghana", 1, 1),
        ("Croacia", "Panamá", 2, 2),
        ("Inglaterra", "Panamá", 2, 0),
        ("Croacia", "Ghana", 2, 1),
]
    


    # Actualizar estadísticas
    grupos_actualizados = actualizar_resultados(grupos, resultados)

    return render(request, 'index.html', {
    'title': 'Mundial 2026: Mexico | Estados Unidos | Canada',
    'mi_variable': 'En esta pagina podrán ver los grupos que se estarán jugando en el mundial',
    'nombre': nombre,
    'grupos': grupos
})
    #return HttpResponse(layout+html)

def imagenes(request):
    return  render(request, 'imagenes.html')

def imagenes2(request):
    return  render(request, 'hola_mundo.html')

def pagina(request,redirigir=0):
    if redirigir ==1:
        return redirect('Contacto', nombre="Carlos", apellido="Salazar")
    return render(request,'pagina.html')

def contacto(request,nombre="", apellido=""):
    html=""
    if nombre and apellido:
        html+="<p>El  nombre completo es:</p>"
        html+=f"<h3> {nombre} {apellido}<h3>"

def mostrar_grupos(request):
    grupos = grupos_mund()
    return render(request, 'grupos.html', {'grupos': grupos})

def jugadores(request):
    return render(request, 'jugadores.html')


    #return HttpResponse(layout+f"<h2> Contacto {nombre} {apellido} </h2>" +html)
def estadios(request):
    return render(request, 'estadios.html')

def momentos(request):
    return render(request, 'momentos.html')


def crear_articulo(request, title, content, public):
    articulo =Article(
        title = title,
        content = content,
        public = public
    )
    articulo.save()

    return HttpResponse(f"Usuario Creado: <strong>{articulo.title}</strong> - {articulo.content} ")
    #poner esto en el buscador: http://127.0.0.1:8000/crear-articulo/Tercer Articulo/Esto es todo/True

def save_article(request):
    if request.method == 'POST':
        title = request.POST['title']
        if len(title)<=5:
                return HttpResponse("El titulo es muy pequeño ")
        content = request.POST['content']
        public = request.POST['public']

        articulo =Article(
            title = title,
            content = content,
            public = public
        )
        articulo.save()
        return redirect('comentarios') 
    
    else:
        return HttpResponse("<h2>No se ha podido crear el articulo</h2>")

    

def create_article(request):
    
    articulos = Article.objects.all().order_by('-id')
    return render(request, 'comentarios.html', {
        'articulos': articulos
    })

def articulo(request):
    try:
        articulo = Article.objects.get(title="Superman", public=False)
        response = f"Articulo: <br/> {articulo.id}. {articulo.title}"
    except:
        response = "<h1>Articulo no encontrado</h1>"
    
    return HttpResponse(response)

def editar_articulo(request, id):
    articulo = Article.objects.get(pk=id)
    articulo.title = "Spiderman"
    articulo.content ="Pelicula del 2017"
    articulo.public = True
    articulo.save()
    return HttpResponse(f"Articulo {articulo.id} editado: <strong>{articulo.title}</strong> - {articulo.content} ")

def articulos(request):
    #lo ordena por titulo y solo busca 3 elementos
    #articulos = Article.objects.order_by('title')[:3]
    #original
    articulos = Article.objects.all().order_by('-id')

    #Es un filtro
    #articulos = Article.objects.filter(title="Spiderman") #Por titulo
    #articulos = Article.objects.filter(title__contains="articulo") #por contenido
    #articulos = Article.objects.filter(title__exact="articulo") #Palabra exacta
    #articulos = Article.objects.filter(title__iexact="articulo") #Palabra exacta incluyendo mayusculas
    #articulos = Article.objects.filter(id__gt=11) #Pone los id mayores a 11 gt(greater than)
    #articulos = Article.objects.filter(id__lte=11) #Pone los id menos o igual a 11 lt(less) than)
    #articulos = Article.objects.filter(id__lt=11,title__contains="articulo") #Pone los id menos a 11 lt(less) than y que tenga articulo

    
    #articulos = Article.objects.filter(title= "Articulo",).exclude(public=True)

    #articulos = Article.objects.raw("SELECT * FROM MiApp_article WHERE title='Articulo 2' AND public=1")           
    #return HttpResponse(articulos)
    '''
    articulos = Article.objects.filter(
        Q(title__contains= "2") | Q(title__contains=3)
    )
    '''

    return render(request, 'comentarios.html',{
        'articulos': articulos
    })

def borrar_articulo(request, id):
    articulo = Article.objects.get(pk=id)
    articulo.delete()
    return redirect('comentarios')



def fase_grupos(request):
    partidos_32avos = [
        {"equipo1": "Brasil", "equipo2": "Japón", "goles1": 2, "goles2": 1},
        {"equipo1": "Alemania", "equipo2": "Paraguay", "goles1": 1, "goles2": 1},
        {"equipo1": "Países Bajos", "equipo2": "Marruecos", "goles1": 0, "goles2": 0},
        # ... más partidos
    ]
    return render(request, "pagina.html", {"partidos_32avos": partidos_32avos})
