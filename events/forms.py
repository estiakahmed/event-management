from django import forms
from events.models import Category,Event,Participant

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name','description']
        
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'border-2 border-gray-200 rounded-lg px-4 py-3 focus:border-[#FFC953] focus:ring-2 focus:ring-[#FFE7A3] outline-none transition'
            }),
            'description': forms.Textarea(attrs={
                'rows': 4,
                'class': 'border-2 border-gray-200 rounded-lg px-4 py-3 focus:border-[#FFC953] focus:ring-2 focus:ring-[#FFE7A3] outline-none transition'
            }),
        }
        
        
        
class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['name','description','category','date','time','location','image']

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full border-2 border-gray-200 rounded-lg px-4 py-3 focus:border-[#FFC953] focus:ring-2 focus:ring-[#FFE7A3] outline-none'
            }),
            'category': forms.Select(attrs={
                'class': 'w-full border-2 border-gray-200 rounded-lg px-4 py-3 focus:border-[#FFC953] focus:ring-2 focus:ring-[#FFE7A3]'
            }),
            'date': forms.DateInput(attrs={
                'type':'date',
                'class':'w-full border-2 border-gray-200 rounded-lg px-4 py-3 focus:border-[#FFC953]'
            }),
            'time': forms.TimeInput(attrs={
                'type':'time',
                'class':'w-full border-2 border-gray-200 rounded-lg px-4 py-3 focus:border-[#FFC953]'
            }),
            'location': forms.TextInput(attrs={
                'class':'w-full border-2 border-gray-200 rounded-lg px-4 py-3 focus:border-[#FFC953]'
            }),
            'image': forms.FileInput(attrs={
                'class':'w-full border-2 border-dashed border-gray-300 rounded-lg px-4 py-6 bg-gray-50 hover:border-[#FFC953]'
            }),
            'description': forms.Textarea(attrs={
                'rows':4,
                'class':'w-full border-2 border-gray-200 rounded-lg px-4 py-3 focus:border-[#FFC953]'
            }),
        }
        
        
        
        
        
        
        
class AddParticipantForm(forms.ModelForm):
    class Meta:
        model = Participant
        fields = ['name', 'email', 'event']

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full border-2 border-gray-200 rounded-lg px-4 py-3 focus:border-[#FFC953] focus:ring-2 focus:ring-[#FFE7A3] outline-none'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'w-full border-2 border-gray-200 rounded-lg px-4 py-3 focus:border-[#FFC953] focus:ring-2 focus:ring-[#FFE7A3] outline-none'
            }),
            'event': forms.SelectMultiple(attrs={
                'class': 'w-full border-2 border-gray-200 rounded-lg px-4 py-3 h-40 focus:border-[#FFC953] focus:ring-2 focus:ring-[#FFE7A3] outline-none'
            }),
        }

        
        