from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.middleware.csrf import get_token
import json

from .models import Food, Table, Reservation, CATEGORY_CHOICES
from .forms import RegisterForm, LoginForm


def auth_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    register_form = RegisterForm()
    login_form    = LoginForm()

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'register':
            register_form = RegisterForm(request.POST)
            if register_form.is_valid():
                user = register_form.save()
                login(request, user)
                messages.success(request, "Ro'yxatdan muvaffaqiyatli o'tdingiz!")
                return redirect('home')
            else:
                messages.error(request, "Xatolik! Ma'lumotlarni tekshiring.")

        elif action == 'login':
            login_form = LoginForm(request, data=request.POST)
            if login_form.is_valid():
                user = login_form.get_user()
                login(request, user)
                messages.success(request, f"Xush kelibsiz, {user.username}!")
                return redirect('home')
            else:
                messages.error(request, "Login yoki parol noto'g'ri!")

    return render(request, 'restaurant_app/auth.html', {
        'register_form': register_form,
        'login_form':    login_form,
    })


@login_required
def home_view(request):
    return render(request, 'restaurant_app/home.html')


@login_required
def about_view(request):
    return render(request, 'restaurant_app/about.html')


@login_required
def menu_view(request):
    return render(request, 'restaurant_app/menu.html', {
        'fastfoods': Food.objects.filter(category='fastfood', is_available=True),
        'nationals': Food.objects.filter(category='national', is_available=True),
        'desserts':  Food.objects.filter(category='dessert',  is_available=True),
        'drinks':    Food.objects.filter(category='drinks',   is_available=True),
    })


@login_required
def reservation_view(request, food_id):
    food      = get_object_or_404(Food, id=food_id)
    tables    = Table.objects.all().order_by('number')
    all_foods = Food.objects.filter(is_available=True)

    # Build {table_number: [{date, time}, ...]} for JS
    booked = {}
    for r in Reservation.objects.filter(status='confirmed').select_related('table'):
        key = str(r.table.number)
        booked.setdefault(key, []).append({
            'date': str(r.reservation_date),
            'time': str(r.reservation_time),
        })

    return render(request, 'restaurant_app/reservation.html', {
        'food':                    food,
        'tables':                  tables,
        'all_foods':               all_foods,
        'table_reservations_json': json.dumps(booked),
    })


@login_required
@require_POST
def create_reservation(request):
    try:
        data         = json.loads(request.body)
        table_number = data.get('table_number')
        food_id      = data.get('food_id')
        res_date     = data.get('date')
        res_time     = data.get('time')
        extra_ids    = data.get('extra_foods', [])

        table = Table.objects.get(number=table_number)
        food  = Food.objects.get(id=food_id)

        if Reservation.objects.filter(
            table=table,
            reservation_date=res_date,
            reservation_time=res_time,
            status='confirmed'
        ).exists():
            return JsonResponse({'success': False, 'message': 'Bu vaqtda stol band!'})

        reservation = Reservation.objects.create(
            user=request.user,
            table=table,
            food=food,
            reservation_date=res_date,
            reservation_time=res_time,
            status='confirmed',
        )
        if extra_ids:
            reservation.extra_foods.set(Food.objects.filter(id__in=extra_ids))

        return JsonResponse({
            'success': True,
            'message': f'Stol #{table_number} muvaffaqiyatli band qilindi!'
        })

    except Table.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Stol topilmadi!'})
    except Food.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Taom topilmadi!'})
    except Exception as e:
        return JsonResponse({'success': False, 'message': f'Xatolik: {str(e)}'})


@login_required
def logout_view(request):
    logout(request)
    return redirect('auth')
