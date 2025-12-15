from django.contrib.auth.mixins import UserPassesTestMixin, LoginRequiredMixin
from django.views.generic import TemplateView
from hotels.models import Hotel, Room
from reservations.models import Reservation
from payments.models import Payment
from django.contrib.auth import get_user_model
from django.db.models import Sum

User = get_user_model()

class AdminRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff

class AdminDashboardView(LoginRequiredMixin, AdminRequiredMixin, TemplateView):
    template_name = 'dashboard/admin_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        hotels = Hotel.objects.all()
        hotel_data = []
        for hotel in hotels:
            reservations = Reservation.objects.filter(room__hotel=hotel)
            payments = Payment.objects.filter(reservation__in=reservations)
            revenue_expected = reservations.aggregate(total=Sum('room__price'))['total'] or 0
            revenue_realized = payments.filter(status='completed').aggregate(total=Sum('amount'))['total'] or 0

            hotel_data.append({
                'hotel': hotel,
                'num_reservations': reservations.count(),
                'num_rooms': hotel.rooms.count(),  # ✅ related_name 'rooms'
                'revenue_expected': revenue_expected,
                'revenue_realized': revenue_realized,
            })

        context['hotel_data'] = hotel_data
        context['total_users'] = User.objects.count()
        context['total_reservations'] = Reservation.objects.count()
        context['total_rooms'] = Room.objects.count()
        context['total_payments'] = Payment.objects.count()
        return context
