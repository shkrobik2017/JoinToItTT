from rest_framework.permissions import BasePermission


class IsAdminUserType(BasePermission):
    """
    Allows access only to authenticated users with type set to ``admin``.
    """

    def has_permission(self, request, view):
        """
        Return True if the user is authenticated and has admin type.
        """
        return request.user.is_authenticated and request.user.type == "admin"