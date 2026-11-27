
from django import forms
from .models import Propiedad


class PropiedadForm(forms.ModelForm):
    class Meta:
        model = Propiedad

        fields = [
            'tipo',
            'direccion',
            'region',
            'comuna',
            'superficie',
            'dormitorios',
            'banos',
            'estacionamientos',
            'descripcion',
            'valor_arriendo',
            'gastos_comunes',
            'estado',
        ]
        labels = {
            'banos': 'Baños',
        }

        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 4}),
        }

    def clean_valor_arriendo(self):
        valor = self.cleaned_data['valor_arriendo']

        if valor <= 0:
            raise forms.ValidationError(
                'El valor del arriendo debe ser mayor que cero.'
            )

        return valor

    def clean_superficie(self):
        superficie = self.cleaned_data['superficie']

        if superficie <= 0:
            raise forms.ValidationError(
                'La superficie debe ser mayor que cero.'
            )

        return superficie
