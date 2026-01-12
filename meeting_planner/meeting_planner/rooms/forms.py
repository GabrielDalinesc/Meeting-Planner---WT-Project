from django import forms
from rooms.models import Room


class RoomSearchForm(forms.Form):
    CAPACITY_CHOICES = [('', 'Any capacity')] + Room.CAPACITY_CHOICES
    
    capacity = forms.IntegerField(
        required=False,
        widget=forms.Select(choices=CAPACITY_CHOICES, attrs={
            'class': 'form-control'
        })
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['capacity'].widget = forms.Select(
            choices=[('', 'Any capacity')] + Room.CAPACITY_CHOICES,
            attrs={'class': 'form-control'}
        )


class RoomForm(forms.ModelForm):

    class Meta:
        model = Room
        fields = ['name', 'capacity', 'description', 'location']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'capacity': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
        }
