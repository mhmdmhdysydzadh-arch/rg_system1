from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Contract


@login_required
def contract_list(request):
    contracts = Contract.objects.filter(is_active=True)
    return render(request, 'contracts/contract_list.html', {'contracts': contracts})


@login_required
def contract_detail(request, pk):
    contract = get_object_or_404(Contract, pk=pk)
    return render(request, 'contracts/contract_detail.html', {'contract': contract})