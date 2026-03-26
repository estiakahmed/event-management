from django import forms
from events.models import Category,Event
from django.contrib.auth.models import User,Permission,Group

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
        
        
        
        
        
INPUT_CLASS = 'w-full border-2 border-gray-200 rounded-lg px-4 py-3 focus:border-[#FFC953] focus:ring-2 focus:ring-[#FFE7A3] outline-none'
      
        
class SignupForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': INPUT_CLASS})
    )
    
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': INPUT_CLASS}),
        label="Confirm Password"
    )
    class Meta:
        model = User 
        
        fields = ['first_name','last_name','username','email','password']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': INPUT_CLASS}),
            'last_name': forms.TextInput(attrs={'class': INPUT_CLASS}),
            'username': forms.TextInput(attrs={'class': INPUT_CLASS}),
            'email': forms.EmailInput(attrs={'class': INPUT_CLASS}),
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        
        if password and confirm_password and password != confirm_password:
             self.add_error('confirm_password', "Passwords do not match")
        
        return cleaned_data
        
        
        


class GroupForm(forms.ModelForm):
    permissions = forms.ModelMultipleChoiceField(
        queryset=Permission.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    class Meta:
        model = Group
        fields = ['name', 'permissions']
        
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full border-2 border-gray-200 rounded-lg px-4 py-3 focus:border-[#FFC953] outline-none'
            })
        }