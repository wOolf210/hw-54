


from rest_framework.permissions import BasePermission,SAFE_METHODS

class IsReadOnlyOrAuthenticated(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return request.user and request.user.is_authenticated

class DenyPythonCourse(BasePermission):
    def has_object_permission(self, request, view,obj):
        if request.method in SAFE_METHODS:
            title=(getattr(obj,"title","") or "").strip().lower()
            return title!="python"
        return True

