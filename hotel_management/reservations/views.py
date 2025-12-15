from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Reservation
from payments.models import Payment

class ReservationListView(LoginRequiredMixin, ListView):
    model = Reservation
    template_name = 'reservations/reservation_list.html'
    context_object_name = 'reservations'

    def get_queryset(self):
        # L'utilisateur voit seulement ses propres réservations
        return Reservation.objects.filter(user=self.request.user)

class ReservationCreateView(LoginRequiredMixin, CreateView):
    model = Reservation
    template_name = 'reservations/reservation_form.html'
    fields = ['room', 'check_in', 'check_out', 'guests']
    success_url = reverse_lazy('reservations:reservation_list')

    def form_valid(self, form):
        # Associer la réservation à l'utilisateur connecté
        form.instance.user = self.request.user
        response = super().form_valid(form)

        # Créer un paiement associé à cette réservation
        Payment.objects.create(
            reservation=self.object,
            amount=self.object.room.price,
            status='pending',
            paid_at=None
        )
        return response
