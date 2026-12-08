from django import forms
from comentarios.models import comentario as ComentarioModel

class ComentarioForm(forms.ModelForm):
    class Meta:
        model = ComentarioModel
        fields = "__all__"  
