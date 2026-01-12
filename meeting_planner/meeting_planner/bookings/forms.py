from django import forms
from bookings.models import Booking


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['room', 'purpose', 'date', 'start_time', 'end_time']
        widgets = {
            'room': forms.Select(attrs={'class': 'form-control'}),
            'purpose': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Meeting purpose'
            }),
            'date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'start_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time'
            }),
            'end_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time'
            }),
        }


class BookingSearchForm(forms.Form):
    PERIOD_CHOICES = [
        ('all', 'All time'),
        ('today', 'Today'),
        ('upcoming', 'Upcoming'),
        ('past', 'Past'),
    ]
    
    period = forms.ChoiceField(
        choices=PERIOD_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    room = forms.ModelChoiceField(
        queryset=None,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    def __init__(self, *args, **kwargs):
        from rooms.models import Room
        super().__init__(*args, **kwargs)
        self.fields['room'].queryset = Room.objects.all()
