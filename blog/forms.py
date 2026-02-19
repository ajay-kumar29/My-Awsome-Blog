from django import forms 
from blog.models import blogModel

class BlogForm(forms.ModelForm):
    class Meta:
        model = blogModel
        fields = "__all__"