from django.shortcuts import render, redirect, get_object_or_404
from .models import Perfume
from .forms import PerfumeForm


def home(request):
    return render(request, 'home.html')


def showPerfumes(request):
    perfumes = Perfume.objects.all()
    return render(request, 'showPerfumes.html', {'perfumes': perfumes})


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


# ADD PERFUME
def addPerfume(request):
    form = PerfumeForm()

    if request.method == "POST":
        form = PerfumeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('perfumes')

    return render(request, 'addPerfume.html', {'form': form})


# DELETE PERFUME
def deletePerfume(request, id):
    perfume = get_object_or_404(Perfume, id=id)
    perfume.delete()
    return redirect('perfumes')


from django.shortcuts import render, get_object_or_404, redirect
from .models import Perfume
from .forms import PerfumeForm

# update PERFUME
def updatePerfume(request, id):
    perfume = get_object_or_404(Perfume, id=id)

    if request.method == "POST":
        form = PerfumeForm(request.POST, request.FILES, instance=perfume)
        if form.is_valid():
            form.save()
            return redirect('perfumes')
    else:
        form = PerfumeForm(instance=perfume)

    return render(request, 'updatePerfume.html', {'form': form})