from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend


class EmailBackend(ModelBackend):
    """
    Authenticate users with either email or username + password.
    """

    def authenticate(self, request, username=None, password=None, email=None, **kwargs):
        identifier = (email or username or "").strip()
        if not identifier or not password:
            return None

        UserModel = get_user_model()
        if "@" in identifier:
            user = UserModel.objects.filter(email__iexact=identifier).order_by("id").first()
        else:
            user = UserModel.objects.filter(username__iexact=identifier).order_by("id").first()

        if user and user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None
