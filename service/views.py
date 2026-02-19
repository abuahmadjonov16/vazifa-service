from django.shortcuts import render, get_object_or_404
from .models import ServiceCategory, Mechanic, Service



def home(request):
    categories = ServiceCategory.objects.all()
    mechanics = Mechanic.objects.all()
    services = Service.objects.select_related('category', 'mechanic')

    return render(request, 'home.html', {
        'categories': categories,
        'mechanics': mechanics,
        'services': services
    })



def category_services(request, category_id):
    services = Service.objects.filter(
        category_id=category_id,
        is_available=True
    )
    return render(request, 'category.html', {'services': services})



def service_detail(request, service_id):
    service = get_object_or_404(Service, id=service_id)

    other_services = Service.objects.filter(
        mechanic=service.mechanic
    ).exclude(id=service.id)

    return render(request, 'service_detail.html', {
        'service': service,
        'other_services': other_services
    })



def mechanic_services(request, mechanic_id):
    mechanic = get_object_or_404(Mechanic, id=mechanic_id)
    services = Service.objects.filter(mechanic=mechanic)

    return render(request, 'mechanic_services.html', {
        'mechanic': mechanic,
        'services': services
    })



def mechanic_detail(request, mechanic_id):
    mechanic = get_object_or_404(Mechanic, id=mechanic_id)
    services = Service.objects.filter(mechanic=mechanic)

    return render(request, 'mechanic_detail.html', {
        'mechanic': mechanic,
        'services': services,
        'count': services.count()
    })

