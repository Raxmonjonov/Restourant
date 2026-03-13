from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.html import format_html
from .models import CustomUser, Food, Table, Reservation



@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display      = ('username', 'email', 'phone', 'is_staff', 'date_joined')
    list_filter       = ('is_staff', 'is_superuser', 'is_active')
    search_fields     = ('username', 'email', 'phone')
    ordering          = ('-date_joined',)
    filter_horizontal = ('groups', 'user_permissions')

    fieldsets = (
        (None,                   {'fields': ('username', 'password')}),
        ("Shaxsiy ma'lumotlar",  {'fields': ('first_name', 'last_name', 'email', 'phone')}),
        ('Ruxsatlar',            {'fields': ('is_active', 'is_staff', 'is_superuser',
                                             'groups', 'user_permissions')}),
        ('Sanalar',              {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields':  ('username', 'email', 'phone', 'password1', 'password2'),
        }),
    )



@admin.register(Food)
class FoodAdmin(admin.ModelAdmin):
    list_display   = ('name', 'show_category', 'show_price', 'is_available')
    list_filter    = ('category', 'is_available')
    list_editable  = ('is_available',)
    search_fields  = ('name', 'description')
    ordering       = ('category', 'name')

    fieldsets = (
        ("Asosiy ma'lumotlar", {'fields': ('name', 'description', 'image')}),
        ('Narx va kategoriya', {'fields': ('category', 'price', 'is_available')}),
    )

    def show_category(self, obj):
        icons = {
            'fastfood': '🍔 Fast Food',
            'national': '🍚 Milliy',
            'dessert':  '🍰 Shirinlik',
            'drinks':   '☕ Ichimlik',
        }
        return icons.get(obj.category, obj.category)
    show_category.short_description = 'Kategoriya'
    show_category.admin_order_field = 'category'

    def show_price(self, obj):
        return f"{obj.price:,} so'm"
    show_price.short_description = 'Narx'
    show_price.admin_order_field = 'price'



@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display  = ('show_number', 'capacity', 'show_vip')
    list_filter   = ('is_vip',)
    ordering      = ('number',)

    fieldsets = (
        ("Stol ma'lumotlari", {'fields': ('number', 'capacity', 'is_vip')}),
    )

    def show_number(self, obj):
        return f'Stol #{obj.number}'
    show_number.short_description = 'Stol raqami'
    show_number.admin_order_field = 'number'

    def show_vip(self, obj):
        return '⭐ VIP' if obj.is_vip else 'Oddiy'
    show_vip.short_description = 'Turi'
    show_vip.admin_order_field = 'is_vip'



@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display      = ('show_user', 'show_table', 'show_food',
                         'reservation_date', 'reservation_time', 'guests', 'show_status')
    list_filter       = ('status', 'reservation_date')
    search_fields     = ('user__username', 'user__email')
    ordering          = ('-created_at',)
    readonly_fields   = ('created_at',)
    filter_horizontal = ('extra_foods',)

    fieldsets = (
        ("Bron ma'lumotlari", {
            'fields': ('user', 'table', 'reservation_date', 'reservation_time', 'guests')
        }),
        ('Taomlar', {
            'fields': ('food', 'extra_foods')
        }),
        ('Holat va izoh', {
            'fields': ('status', 'notes', 'created_at')
        }),
    )

    def show_user(self, obj):
        return obj.user.username
    show_user.short_description = 'Foydalanuvchi'
    show_user.admin_order_field = 'user__username'

    def show_table(self, obj):
        return f'Stol #{obj.table.number}'
    show_table.short_description = 'Stol'
    show_table.admin_order_field = 'table__number'

    def show_food(self, obj):
        return obj.food.name if obj.food else '—'
    show_food.short_description = 'Asosiy taom'

    def show_status(self, obj):
        colors = {
            'confirmed': '#28a745',
            'pending':   '#fd7e14',
            'cancelled': '#dc3545',
        }
        labels = {
            'confirmed': '✅ Tasdiqlangan',
            'pending':   '⏳ Kutilmoqda',
            'cancelled': '❌ Bekor',
        }
        c = colors.get(obj.status, 'gray')
        l = labels.get(obj.status, obj.status)
        return format_html(
            '<b style="color:{}; padding:2px 6px; border-radius:4px;">{}</b>', c, l
        )
    show_status.short_description = 'Holat'
    show_status.admin_order_field = 'status'
