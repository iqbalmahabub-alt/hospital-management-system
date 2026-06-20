from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from billing.permissions import BillingPermission
from .models import Bill
from .serializers import BillSerializer


class BillViewSet(viewsets.ModelViewSet):
    queryset = Bill.objects.all()
    serializer_class = BillSerializer
    permission_classes = [BillingPermission]  

    @action(detail=True, methods=['post'])
    def mark_paid(self, request, pk=None):
        bill = self.get_object()
        bill.status = 'paid'
        bill.save()
        return Response({'message': 'Bill marked as paid'})