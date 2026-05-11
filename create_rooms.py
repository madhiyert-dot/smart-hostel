import os
from decimal import Decimal

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

import django

django.setup()

from hostels.models import HostelBlock, Room

block = HostelBlock.objects.first()
if block is None:
    block = HostelBlock.objects.create(
        name='Block A',
        description='Auto-generated block',
        gender='MIXED',
        total_rooms=10,
    )
    print('Created block:', block.name)
else:
    print('Using block:', block.name)

created = 0
existing = 0
for i in range(1, 11):
    number = str(i)
    room, created_flag = Room.objects.get_or_create(
        block=block,
        room_number=number,
        defaults={
            'capacity': 2,
            'occupancy': 0,
            'price_per_semester': Decimal('1000.00'),
        },
    )
    if created_flag:
        created += 1
        print('Created room', room.room_number)
    else:
        existing += 1
        print('Already exists room', room.room_number)

print('Created:', created, 'Existing:', existing)
