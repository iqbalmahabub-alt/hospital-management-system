from rest_framework.permissions import BasePermission


class AdminReceptionistOrPatient(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role in ['admin', 'receptionist', 'patient']
        )