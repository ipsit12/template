from django.shortcuts import render,redirect,get_object_or_404
from .models import Contact , Profile
# Create your views here.
def index(request):
    contacts = Contact.objects.all()
    return render(request, 'index.html', {'contacts': contacts})
    
def add(request):
    if request.method == 'POST':
        Contact.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            message=request.POST.get('message')
        )
        return redirect('index')  # Optional but recommended
    return render(request,'index.html')
    
def profile(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        image = request.FILES.get('image')

        Profile.objects.create(
            name=name,
            image=image
        )

        return redirect('index')

    return render(request, 'index.html')   
def delete(request,id):
    contact = get_object_or_404(Contact, id=id)
    contact.delete()
    return render (request , 'index.html')