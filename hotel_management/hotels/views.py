from django.views.generic import ListView
from .models import Hotel

class HotelListView(ListView):
    model = Hotel
    template_name = 'hotels/hotel_list.html'
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Hotel

# Liste des hôtels
class HotelListView(ListView):
    model = Hotel
    template_name = 'hotels/hotel_list.html'
    context_object_name = 'hotels'

# Détail d'un hôtel
class HotelDetailView(DetailView):
    model = Hotel
    template_name = 'hotels/hotel_detail.html'
    context_object_name = 'hotel'

# Créer un hôtel
class HotelCreateView(CreateView):
    model = Hotel
    template_name = 'hotels/hotel_form.html'
    fields = ['name', 'city', 'description', 'image']
    success_url = reverse_lazy('hotels:hotel_list')

# Modifier un hôtel
class HotelUpdateView(UpdateView):
    model = Hotel
    template_name = 'hotels/hotel_form.html'
    fields = ['name', 'city', 'description', 'image']
    success_url = reverse_lazy('hotels:hotel_list')

# Supprimer un hôtel
class HotelDeleteView(DeleteView):
    model = Hotel
    template_name = 'hotels/hotel_confirm_delete.html'
    success_url = reverse_lazy('hotels:hotel_list')
