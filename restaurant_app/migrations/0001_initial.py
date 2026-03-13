from django.conf import settings
from django.db import migrations, models
import django.contrib.auth.models
import django.contrib.auth.validators
import django.db.models.deletion
import django.utils.timezone


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('auth', '0012_alter_user_first_name_max_length'),
    ]

    operations = [
        migrations.CreateModel(
            name='CustomUser',
            fields=[
                ('id',           models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('password',     models.CharField(max_length=128, verbose_name='password')),
                ('last_login',   models.DateTimeField(blank=True, null=True, verbose_name='last login')),
                ('is_superuser', models.BooleanField(default=False, verbose_name='superuser status')),
                ('username',     models.CharField(
                    error_messages={'unique': 'A user with that username already exists.'},
                    max_length=150, unique=True,
                    validators=[django.contrib.auth.validators.UnicodeUsernameValidator()],
                    verbose_name='username')),
                ('first_name',   models.CharField(blank=True, max_length=150, verbose_name='first name')),
                ('last_name',    models.CharField(blank=True, max_length=150, verbose_name='last name')),
                ('email',        models.EmailField(blank=True, max_length=254, verbose_name='email address')),
                ('is_staff',     models.BooleanField(default=False, verbose_name='staff status')),
                ('is_active',    models.BooleanField(default=True, verbose_name='active')),
                ('date_joined',  models.DateTimeField(default=django.utils.timezone.now, verbose_name='date joined')),
                ('phone',        models.CharField(blank=True, default='', max_length=20)),
                ('groups',       models.ManyToManyField(
                    blank=True, related_name='user_set', related_query_name='user',
                    to='auth.group', verbose_name='groups')),
                ('user_permissions', models.ManyToManyField(
                    blank=True, related_name='user_set', related_query_name='user',
                    to='auth.permission', verbose_name='user permissions')),
            ],
            options={'verbose_name': 'user', 'verbose_name_plural': 'users', 'abstract': False, 'swappable': 'AUTH_USER_MODEL'},
            managers=[('objects', django.contrib.auth.models.UserManager())],
        ),
        migrations.CreateModel(
            name='Food',
            fields=[
                ('id',          models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name',        models.CharField(max_length=200, verbose_name='Nomi')),
                ('description', models.TextField(blank=True, default='', verbose_name='Tavsif')),
                ('price',       models.PositiveIntegerField(default=0, verbose_name="Narx (so'm)")),
                ('category',    models.CharField(
                    choices=[('fastfood','Fast Food'),('national','Milliy Taomlar'),
                             ('dessert','Shirinliklar'),('drinks','Ichimliklar')],
                    default='fastfood', max_length=20, verbose_name='Kategoriya')),
                ('image',       models.ImageField(blank=True, null=True, upload_to='foods/', verbose_name='Rasm')),
                ('is_available',models.BooleanField(default=True, verbose_name='Mavjud')),
                ('created_at',  models.DateTimeField(auto_now_add=True)),
            ],
            options={'verbose_name':'Taom','verbose_name_plural':'Taomlar','ordering':['category','name']},
        ),
        migrations.CreateModel(
            name='Table',
            fields=[
                ('id',       models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('number',   models.PositiveSmallIntegerField(default=1, verbose_name='Stol raqami')),
                ('capacity', models.PositiveSmallIntegerField(default=4, verbose_name="Sig'imlilik")),
                ('is_vip',   models.BooleanField(default=False, verbose_name='VIP')),
            ],
            options={'verbose_name':'Stol','verbose_name_plural':'Stollar','ordering':['number']},
        ),
        migrations.AddConstraint(
            model_name='table',
            constraint=models.UniqueConstraint(fields=['number'], name='unique_table_number'),
        ),
        migrations.CreateModel(
            name='Reservation',
            fields=[
                ('id',               models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('reservation_date', models.DateField(verbose_name='Sana')),
                ('reservation_time', models.TimeField(verbose_name='Vaqt')),
                ('guests',           models.PositiveSmallIntegerField(default=1, verbose_name='Mehmonlar soni')),
                ('notes',            models.TextField(blank=True, default='', verbose_name='Izoh')),
                ('status',           models.CharField(
                    choices=[('pending','Kutilmoqda'),('confirmed','Tasdiqlangan'),('cancelled','Bekor qilingan')],
                    default='confirmed', max_length=20, verbose_name='Holat')),
                ('created_at',       models.DateTimeField(auto_now_add=True, verbose_name='Yaratilgan')),
                ('user',    models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,
                            related_name='reservations', to=settings.AUTH_USER_MODEL, verbose_name='Foydalanuvchi')),
                ('table',   models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,
                            related_name='reservations', to='restaurant_app.table', verbose_name='Stol')),
                ('food',    models.ForeignKey(blank=True, null=True,
                            on_delete=django.db.models.deletion.SET_NULL,
                            related_name='reservations', to='restaurant_app.food', verbose_name='Asosiy taom')),
                ('extra_foods', models.ManyToManyField(
                            blank=True, related_name='extra_reservations',
                            to='restaurant_app.food', verbose_name="Qo'shimcha taomlar")),
            ],
            options={'verbose_name':'Bron','verbose_name_plural':'Bronlar','ordering':['-created_at']},
        ),
    ]
