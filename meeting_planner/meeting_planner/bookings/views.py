from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from datetime import datetime, date
from .models import Booking
from .forms import BookingForm, BookingSearchForm
from rooms.models import Room


@login_required
def dashboard(request):
    """Main dashboard showing all rooms and their bookings"""
    rooms = Room.objects.all()
    today = date.today()
    
    upcoming_bookings = Booking.objects.filter(
        status='confirmed',
        date__gte=today
    ).order_by('date', 'start_time')[:20]

    context = {
        'rooms': rooms,
        'upcoming_bookings': upcoming_bookings,
        'today': today,
    }
    return render(request, 'bookings/dashboard.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def create_booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user

            has_conflict, conflicting_booking = Booking.check_conflict(
                room=booking.room,
                date=booking.date,
                start_time=booking.start_time,
                end_time=booking.end_time
            )

            if has_conflict:
                messages.error(
                    request,
                    f'Conflict: Room is already booked from {conflicting_booking.start_time} '
                    f'to {conflicting_booking.end_time} on {conflicting_booking.date}.'
                )
                return redirect('create_booking')

            try:
                booking.save()
                messages.success(request, 'Booking created successfully!')
                return redirect('my_bookings')
            except Exception as e:
                messages.error(request, f'Error creating booking: {str(e)}')
                return redirect('create_booking')
    else:
        form = BookingForm()

    rooms = Room.objects.all()
    context = {
        'form': form,
        'rooms': rooms,
    }
    return render(request, 'bookings/create_booking.html', context)


@login_required
def my_bookings(request):
    form = BookingSearchForm(request.GET or None)
    bookings = request.user.bookings.all().order_by('-date', '-start_time')

    if form.is_valid():
        period = form.cleaned_data.get('period')
        today = date.today()

        if period == 'today':
            bookings = bookings.filter(date=today)
        elif period == 'upcoming':
            bookings = bookings.filter(date__gte=today)
        elif period == 'past':
            bookings = bookings.filter(date__lt=today)

        if form.cleaned_data.get('room'):
            bookings = bookings.filter(room=form.cleaned_data['room'])

    context = {
        'bookings': bookings,
        'form': form,
    }
    return render(request, 'bookings/my_bookings.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def edit_booking(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id)

    if booking.user != request.user and not request.user.profile.is_admin:
        messages.error(request, 'You do not have permission to edit this booking.')
        return redirect('my_bookings')

    if request.method == 'POST':
        form = BookingForm(request.POST, instance=booking)
        if form.is_valid():
            updated_booking = form.save(commit=False)

            has_conflict, conflicting_booking = Booking.check_conflict(
                room=updated_booking.room,
                date=updated_booking.date,
                start_time=updated_booking.start_time,
                end_time=updated_booking.end_time,
                exclude_id=booking.id
            )

            if has_conflict:
                messages.error(
                    request,
                    f'Conflict: Room is already booked from {conflicting_booking.start_time} '
                    f'to {conflicting_booking.end_time}.'
                )
                return redirect('edit_booking', booking_id=booking.id)

            updated_booking.save()
            messages.success(request, 'Booking updated successfully!')
            return redirect('my_bookings')
    else:
        form = BookingForm(instance=booking)

    context = {
        'form': form,
        'booking': booking,
    }
    return render(request, 'bookings/edit_booking.html', context)


@login_required
@require_http_methods(["POST"])
def cancel_booking(request, booking_id):
    """Cancel a booking"""
    booking = get_object_or_404(Booking, pk=booking_id)

    if booking.user != request.user and not request.user.profile.is_admin:
        messages.error(request, 'You do not have permission to cancel this booking.')
        return redirect('my_bookings')

    if booking.status == 'confirmed':
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, 'Booking cancelled successfully.')
    else:
        messages.info(request, 'This booking has already been cancelled.')

    return redirect('my_bookings')


@login_required
def admin_bookings(request):
    if not request.user.profile.is_admin:
        messages.error(request, 'Access denied.')
        return redirect('dashboard')

    bookings = Booking.objects.all().order_by('-date', '-start_time')

    context = {
        'bookings': bookings,
    }
    return render(request, 'bookings/admin_bookings.html', context)


@login_required
@require_http_methods(["POST"])
def admin_delete_booking(request, booking_id):
    if not request.user.profile.is_admin:
        messages.error(request, 'Access denied.')
        return redirect('dashboard')

    booking = get_object_or_404(Booking, pk=booking_id)
    booking.delete()
    messages.success(request, 'Booking deleted successfully.')
    return redirect('admin_bookings')
