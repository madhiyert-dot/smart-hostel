from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import HostelBlock, Room

@login_required
def hostel_list(request):
    blocks = HostelBlock.objects.all()
    return render(request, 'hostels/hostel_list.html', {'blocks': blocks})

@login_required
def room_list(request, block_id):
    block = get_object_or_404(HostelBlock, id=block_id)
    rooms = block.rooms.all()
    return render(request, 'hostels/room_list.html', {'block': block, 'rooms': rooms})
