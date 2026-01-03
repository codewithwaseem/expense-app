from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms import layout
from .models import Expense


class AddExpencesForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ['amount', 'date', 'description', 'category']
        widgets = {
            'amount': forms.NumberInput(attrs={'placeholder': 'Enter amount'}),
            'date': forms.DateInput(attrs={'type': 'date'}),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Enter description...'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = "post"
        self.helper.form_class = "row g-3"
        self.helper.layout = layout.Layout(

            layout.Row(
                layout.Column('amount', css_class='form-group col-md-6 mb-0'),
                layout.Column('date', css_class='form-group col-md-6 mb-0'),
            ),

            layout.Row(
                layout.Column('category', css_class='form-group col-md-6 mb-0'),
            ),

            layout.Row(
                layout.Column('description', css_class='form-group col-12 mb-0'),
            ),
            layout.Row(
                layout.Column(
                    layout.Submit(
                         'submit',
                        'Add Expense',
                        css_class='btn btn-primary px-4 mt-4'  
                    ),
                        css_class='d-flex justify-content-end col-12'
                )
            )
        )