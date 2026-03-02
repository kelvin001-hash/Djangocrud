from django import forms

from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name','age','course']
        widgets = {
          'first_name': forms.TextInput(attrs={'class':'form-control','placeholder':'enter a name'}),
          'last_name': forms.TextInput(attrs={'class':'form-control'}),
          'age': forms.NumberInput(attrs={'class':'form-control'}),
          'course': forms.Select(choices=[
            ('MIT','MIT'),
            ('Computer Science ','Computer Science'),
            ('Cybersecurity','Cybersecurity'),
            ('Data science','Data science'),
        ],attrs={'class':'form-control'}
        )
     }