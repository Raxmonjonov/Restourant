from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    phone = models.CharField(max_length=20, blank=True, default='')

    class Meta(AbstractUser.Meta):
        swappable = 'AUTH_USER_MODEL'

    def __str__(self):
        return self.username


CATEGORY_CHOICES = [
    ('fastfood', 'Fast Food'),
    ('national', 'Milliy Taomlar'),
    ('dessert', 'Shirinliklar'),
    ('drinks', 'Ichimliklar'),
]

STATUS_CHOICES = [
    ('pending', 'Kutilmoqda'),
    ('confirmed', 'Tasdiqlangan'),
    ('cancelled', 'Bekor qilingan'),
]


class Food(models.Model):
    name = models.CharField(max_length=200, verbose_name='Nomi')
    description = models.TextField(blank=True, default='', verbose_name='Tavsif')
    price = models.PositiveIntegerField(default=0, verbose_name="Narx (so'm)")
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='fastfood',
        verbose_name='Kategoriya',
    )
    image = models.ImageField(upload_to='foods/', blank=True, null=True, verbose_name='Rasm')
    is_available = models.BooleanField(default=True, verbose_name='Mavjud')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Taom'
        verbose_name_plural = 'Taomlar'
        ordering = ['category', 'name']

    def __str__(self):
        return self.name


class Table(models.Model):
    number = models.PositiveSmallIntegerField(verbose_name='Stol raqami', default=1)
    capacity = models.PositiveSmallIntegerField(default=4, verbose_name="Sig'imlilik")
    is_vip = models.BooleanField(default=False, verbose_name='VIP')

    class Meta:
        verbose_name = 'Stol'
        verbose_name_plural = 'Stollar'
        ordering = ['number']
        constraints = [
            models.UniqueConstraint(fields=['number'], name='unique_table_number')
        ]

    def __str__(self):
        return f'Stol #{self.number}' + (' (VIP)' if self.is_vip else '')


class Reservation(models.Model):
    user = models.ForeignKey(
        CustomUser, on_delete=models.CASCADE,
        related_name='reservations', verbose_name='Foydalanuvchi'
    )
    table = models.ForeignKey(
        Table, on_delete=models.CASCADE,
        related_name='reservations', verbose_name='Stol'
    )
    food = models.ForeignKey(
        Food, on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='reservations', verbose_name='Asosiy taom'
    )
    extra_foods = models.ManyToManyField(
        Food, blank=True,
        related_name='extra_reservations', verbose_name="Qo'shimcha taomlar"
    )
    reservation_date = models.DateField(verbose_name='Sana')
    reservation_time = models.TimeField(verbose_name='Vaqt')
    guests = models.PositiveSmallIntegerField(default=1, verbose_name='Mehmonlar soni')
    notes = models.TextField(blank=True, default='', verbose_name='Izoh')
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES,
        default='confirmed', verbose_name='Holat'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Yaratilgan')

    class Meta:
        verbose_name = 'Bron'
        verbose_name_plural = 'Bronlar'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user.username} — Stol #{self.table.number} — {self.reservation_date}'
