from django.shortcuts import render, redirect, get_object_or_404
from .models import apartman
from .forms import ApartmanForm

def apartman_list(request):
    apartmani = apartman.objects.all()
    return render(request, 'apartman_list.html', {'apartmani': apartmani})

def apartman_detail(request, pk):
    apartman_instance = get_object_or_404(apartman, pk=pk)
    return render(request, 'apartman_detail.html', {'apartman': apartman_instance})

def apartman_create(request):
    if request.method == 'POST':
        form = ApartmanForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('apartman_list')
    else:
        form = ApartmanForm()
    return render(request, 'apartman_form.html', {'form': form})

def apartman_update(request, pk):
    apartman_instance = get_object_or_404(apartman, pk=pk)
    if request.method == 'POST':
        form = ApartmanForm(request.POST, instance=apartman_instance)
        if form.is_valid():
            form.save()
            return redirect('apartman_list')
    else:
        form = ApartmanForm(instance=apartman_instance)
    return render(request, 'apartman_update.html', {'form': form})

def apartman_delete(request, pk):
    apartman_instance = get_object_or_404(apartman, pk=pk)
    if request.method == 'POST':
        apartman_instance.delete()
        return redirect('apartman_list')
    return render(request, 'apartman_confirm_delete.html', {'apartman': apartman_instance})