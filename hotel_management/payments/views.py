from django.views.generic import ListView, View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings
from .models import Payment

class PaymentListView(LoginRequiredMixin, ListView):
    model = Payment
    template_name = 'payments/payment_list.html'
    context_object_name = 'payments'

    def get_queryset(self):
        if self.request.user.is_staff:
            return Payment.objects.all()
        return Payment.objects.filter(reservation__user=self.request.user)

class MakePaymentView(LoginRequiredMixin, View):
    def get(self, request, pk):
        payment = get_object_or_404(Payment, pk=pk, reservation__user=request.user)

        # Marquer le paiement comme complété
        payment.status = 'completed'
        payment.paid_at = timezone.now()
        payment.save()

        # Envoyer un email de confirmation
        subject = f"Confirmation de paiement pour votre réservation {payment.reservation.id}"
        message = (
            f"Bonjour {payment.reservation.user.username},\n\n"
            f"Votre paiement de {payment.amount} € pour la réservation "
            f"de la chambre {payment.reservation.room.name} à l'hôtel "
            f"{payment.reservation.room.hotel.name} a été reçu avec succès.\n\n"
            "Merci de votre confiance !\n\n"
            "Cordialement,\nL'équipe Hotel Management"
        )
        recipient_list = [payment.reservation.user.email]
        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, recipient_list)

        return redirect('payments:payment_list')
