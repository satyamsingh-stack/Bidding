from rest_framework.permissions import BasePermission

class IsBidder(BasePermission):
    def has_permission(self,request,view):
        return hasattr(request.user,'role') and request.user.role.roleName=='BIDDER'
    
class IsApprover(BasePermission):
    def has_permission(self,request,view):
        return hasattr(request.user,'role') and request.user.role.roleName=='APPROVER'
    