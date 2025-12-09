from django.shortcuts import render, redirect, get_object_or_404
from .models import Cliente, Produto   # <--- ADICIONEI Produto


# ---------- CLIENTES ----------

def lista_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'clientes/lista.html', {'clientes': clientes})


def cria_cliente(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        celular = request.POST.get('celular')

        Cliente.objects.create(
            nome=nome,
            email=email,
            celular=celular
        )

        return redirect('lista_clientes')

    return render(request, 'clientes/form.html')


def edita_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)

    if request.method == 'POST':
        cliente.nome = request.POST.get('nome')
        cliente.email = request.POST.get('email')
        cliente.celular = request.POST.get('celular')
        cliente.save()

        return redirect('lista_clientes')

    return render(request, 'clientes/form.html', {'cliente': cliente})


def exclui_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)

    if request.method == 'POST':
        cliente.delete()
        return redirect('lista_clientes')

    return render(request, 'clientes/confirm_delete.html', {'cliente': cliente})


# ---------- PRODUTOS ----------

def lista_produtos(request):
    produtos = Produto.objects.all()
    return render(request, 'produtos/lista.html', {'produtos': produtos})


def cria_produto(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        preco = request.POST.get('preco')
        descricao = request.POST.get('descricao')

        Produto.objects.create(
            nome=nome,
            preco=preco,
            descricao=descricao
        )

        return redirect('lista_produtos')

    return render(request, 'produtos/form.html')


def edita_produto(request, id):
    produto = get_object_or_404(Produto, id=id)

    if request.method == 'POST':
        produto.nome = request.POST.get('nome')
        produto.preco = request.POST.get('preco')
        produto.descricao = request.POST.get('descricao')
        produto.save()

        return redirect('lista_produtos')

    return render(request, 'produtos/form.html', {'produto': produto})


def exclui_produto(request, id):
    produto = get_object_or_404(Produto, id=id)

    if request.method == 'POST':
        produto.delete()
        return redirect('lista_produtos')

    return render(request, 'produtos/confirm_delete.html', {'produto': produto})
