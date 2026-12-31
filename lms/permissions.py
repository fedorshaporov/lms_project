from rest_framework.permissions import BasePermission


class IsModer(BasePermission):
    """Разрешает всё пользователям из группы moderators."""

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.groups.filter(name="moderators").exists()
        )


class IsOwner(BasePermission):
    """Разрешает управление объектом только его владельцу."""

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated)

    def has_object_permission(self, request, view, obj):
        return getattr(obj, "owner", None) == request.user


class NotModerator(BasePermission):
    """Создание доступно любому аутентифицированному, кроме модераторов."""

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and not request.user.groups.filter(name="moderators").exists()
        )
