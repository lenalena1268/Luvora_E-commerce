
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.conf import settings


# USER MANAGER
class UserManager(BaseUserManager):

    def create_user(self, email, full_name, password=None, **extra_fields):

        if not email:
            raise ValueError("Email is required")

        email = self.normalize_email(email)

        user = self.model(
            email=email,
            full_name=full_name,
            **extra_fields
        )

        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()

        user.save(using=self._db)
        return user


# USER MODEL
class User(AbstractBaseUser):

    # Match the password column in the SQL design
    password = models.CharField(
        max_length=255,
        db_column="password_hash",
        null=True,
        blank=True
    )

    # AbstractBaseUser normally adds last_login.
    # Our SQL design does not contain that column.
    last_login = None

    full_name = models.CharField(max_length=120)

    email = models.EmailField(
        max_length=255,
        unique=True
    )

    phone = models.CharField(
        max_length=20,
        unique=True,
        null=True,
        blank=True
    )

    profile_image_url = models.TextField(
        null=True,
        blank=True
    )

    is_blocked = models.BooleanField()

    notification_settings = models.JSONField(
        null=True,
        blank=True
    )

    deletion_requested_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["full_name"]

    @property
    def is_active(self):
        return not self.is_blocked

    def __str__(self):
        return self.email

    class Meta:
        db_table = "users"



class Admin(models.Model):

    full_name = models.CharField(max_length=120)

    email = models.EmailField(
        max_length=255,
        unique=True
    )

    password_hash = models.CharField(max_length=255)

    role = models.CharField(
        max_length=30,
        default="manager"
    )

    is_active = models.BooleanField(default=True)

    last_login_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email

    class Meta:
        db_table = "admins"



class Address(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="addresses"
    )

    label = models.CharField(
        max_length=30,
        null=True,
        blank=True
    )

    full_name = models.CharField(max_length=120)

    phone = models.CharField(max_length=20)

    address_line = models.CharField(max_length=255)

    city = models.CharField(max_length=80)

    state = models.CharField(max_length=80)

    pincode = models.CharField(max_length=10)

    is_default = models.BooleanField()

    def __str__(self):
        return f"{self.full_name} - {self.city}"

    class Meta:
        db_table = "addresses"
