from django.shortcuts import render
from .forms import Registration
from .models import Student   
# Create your views here.

def landing(req):
    return render(req,'landing.html')

def register(req):
    if req.method=='POST':
        form=Registration(req.POST,req.FILES)
        if form.is_valid():
            form.save()
           
          
            # n=form.cleaned_data['name']
            # e=form.cleaned_data.get('email')
            # c=form.cleaned_data['contact']
            # i=form.cleaned_data['image']
            # r=form.cleaned_data['resume']
            # print(n,e,c,i,r)
            # Student.objects.create(name=n,email=e,contact=c,image=i,resume=r)
    context ={}
    context['form'] =Registration()
    return render(req,'register.html',context)
    
