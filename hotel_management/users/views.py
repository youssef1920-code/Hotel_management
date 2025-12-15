from django.contrib.auth import get_user_model
from django.views.generic import CreateView, TemplateView
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import render, redirect
from django.contrib import messages
from django.views import View
from django.urls import reverse_lazy
from .forms import CustomUserCreationForm

User = get_user_model()  # CustomUser compatible

# ----- Page d'accueil -----
class HomeView(TemplateView):
    template_name = 'home.html'

# ----- Inscription (CreateView) -----
class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'users/signup.html'
    success_url = reverse_lazy('users:login')

# ----- Connexion -----
class CustomLoginView(LoginView):
    template_name = 'users/login.html'
    redirect_authenticated_user = True  # empêche d'ouvrir le login si déjà connecté

    def get_success_url(self):
        user = self.request.user
        if user.is_staff:
            return reverse_lazy('dashboard:admin_dashboard')
        return reverse_lazy('hotels:hotel_list')

# ----- Déconnexion -----
class CustomLogoutView(LogoutView):
    next_page = reverse_lazy('users:login')

# ----- Inscription manuelle optionnelle -----
class RegisterView(View):
    template_name = 'users/register.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if password != password2:
            messages.error(request, "Les mots de passe ne correspondent pas.")
            return render(request, self.template_name)

        if User.objects.filter(username=username).exists():
            messages.error(request, "Ce nom d'utilisateur existe déjà.")
            return render(request, self.template_name)

        User.objects.create_user(username=username, password=password)
        messages.success(request, "Inscription réussie. Connectez-vous maintenant.")
        return redirect('users:login')
