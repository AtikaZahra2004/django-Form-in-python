from django import forms
from .models import *
from django.core.exceptions import ValidationError

# class Registration(forms.Form):
#     name=forms.CharField()[]
#     email=forms.EmailField()
#     contact=forms.IntegerField()
#     image=forms.ImageField()
#     resume=forms.FileField()

class Registration(forms.ModelForm):
    class Meta:
        model=Student
        fields='__all__'

    def clean(self):
        print(super().clean())
        cleaned_data=super().clean()
        n=cleaned_data.get('name')
        e=cleaned_data.get('email')
        c=cleaned_data.get('contact')
        i=cleaned_data.get('image')
        r=cleaned_data.get('resume')
        print(n,e,c,i,r)
        if not n:
            self.add_error('name',"name not empty")
        elif not (len(n)>=3 and len(n)<=20):
            self.add_error('name','name should be betwn 3 nad 20 chter')
        if not e:
            self.add_error('email','email is not registered')
        elif not e.endswith('@gmail.com'):
            self.add_error('email','only gmail adres are allowd')
        if not c:
            self.add_error('contact','contact is required')
        elif  len(str(c))!=10:
                self.add_error('contact','contact must be 10 digit')
        

        
        

        
    
        
        
            


       


















# class Login(forms.ModelForm):
#     class Meta:
#         model=Student
#         fields=['email','contact']


