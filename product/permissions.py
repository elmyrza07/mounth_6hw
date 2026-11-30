from rest_framework.permissions import BasePermission


class IsModerator(BasePermission):
    """
    Разрешает доступ только авторизованным сотрудникам (is_staff=True).
    Модератор может просматривать, изменять и удалять продукты,
    но не может создавать новые продукты.
    """

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.is_staff
            and request.method != 'POST'
        )

    def has_object_permission(self, request, view, obj):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.is_staff
        )
