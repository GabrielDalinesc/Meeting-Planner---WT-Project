from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .models import Room
from .forms import RoomSearchForm, RoomForm
from bookings.models import Booking


@login_required
def room_list(request):
    form = RoomSearchForm(request.GET or None)
    rooms = Room.objects.all()

    if form.is_valid():
        if form.cleaned_data.get('capacity'):
            rooms = rooms.filter(capacity=form.cleaned_data['capacity'])

    context = {
        'rooms': rooms,
        'form': form,
    }
    return render(request, 'rooms/room_list.html', context)


@login_required
def room_detail(request, room_id):
    room = get_object_or_404(Room, pk=room_id)
    upcoming_bookings = room.bookings.filter(status='confirmed').order_by('date', 'start_time')[:10]

    context = {
        'room': room,
        'upcoming_bookings': upcoming_bookings,
    }
    return render(request, 'rooms/room_detail.html', context)


@login_required
def admin_room_list(request):
    if not request.user.profile.is_admin:
        messages.error(request, 'Access denied.')
        return redirect('dashboard')

    rooms = Room.objects.all()
    context = {'rooms': rooms}
    return render(request, 'rooms/admin_room_list.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def admin_room_create(request):
    if not request.user.profile.is_admin:
        messages.error(request, 'Access denied.')
        return redirect('dashboard')

    if request.method == 'POST':
        form = RoomForm(request.POST)
        if form.is_valid():
            room = form.save()
            messages.success(request, f'Room "{room.name}" created successfully.')
            return redirect('admin_room_list')
    else:
        form = RoomForm()

    return render(request, 'rooms/admin_room_form.html', {'form': form, 'title': 'Create Room'})


@login_required
@require_http_methods(["GET", "POST"])
def admin_room_update(request, room_id):
    if not request.user.profile.is_admin:
        messages.error(request, 'Access denied.')
        return redirect('dashboard')

    room = get_object_or_404(Room, pk=room_id)

    if request.method == 'POST':
        form = RoomForm(request.POST, instance=room)
        if form.is_valid():
            form.save()
            messages.success(request, f'Room "{room.name}" updated successfully.')
            return redirect('admin_room_list')
    else:
        form = RoomForm(instance=room)

    return render(request, 'rooms/admin_room_form.html', {'form': form, 'room': room, 'title': 'Edit Room'})


@login_required
@require_http_methods(["POST"])
def admin_room_delete(request, room_id):
    if not request.user.profile.is_admin:
        messages.error(request, 'Access denied.')
        return redirect('dashboard')

    room = get_object_or_404(Room, pk=room_id)
    room_name = room.name
    room.delete()
    messages.success(request, f'Room "{room_name}" deleted successfully.')
    return redirect('admin_room_list')
