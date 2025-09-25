from django.shortcuts import render

# Create your views here.
def index(request):
    contexto = {"clientes": ["Davi"], "produtos": ["Livro", "Boneco", "Videogame"]}
    return render(request, 'karendavi/index.html', contexto)

def carrinho(request):
    return render(request, 'karendavi/carrinho.html')

def sobre(request):
    return render(request, 'karendavi/sobre.html')

