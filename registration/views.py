from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect

def register_view(request):
    if request.method == "POST":
        # Se for POST, retorna o form com os dados
        user_form = UserCreationForm(request.POST)
        if user_form.is_valid():
            user_form.save()
            return redirect('login')
    else:
        # Se não for POST, retorna o form vazio
        user_form = UserCreationForm()

    return render (
        request,
        'register.html',
        {'user_form': user_form}
    )

def login_view(request):
    if request.method == "POST":
        # Instância do form com os dados enviados (user, password)
        login_form = AuthenticationForm(request, data=request.POST)

        # Verifica se os dados são válidos (user, password)
        if login_form.is_valid():
            # Sendo válido, captura os dados autenticados
            user = login_form.get_user() # user recebe os dados
            login(request, user) # Login na sessão
            return redirect ('collaborator-list')
    else:
        login_form = AuthenticationForm()

    """
    Caso os dados não forem válidos "if login_form.is_valid() == False", a renderização abaixo acontecerá e o form terá erros
    Assim, ele já exibirá as mensagens de erros padrão do Django
    """
    return render (
        request,
        'login.html',
        {'login_form': login_form}
    )


def logout_view(request):
    logout(request)
    return render (
        request,
        'logout.html'
    )