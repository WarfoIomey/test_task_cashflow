from django.forms import (
    CharField,
    DecimalField,
    DateField,
    DateInput,
    Form,
    ModelForm,
    ModelChoiceField,
    Select,
    Textarea,
    ValidationError,
)

from .mixins import UserFormMixin
from .models import Category, Subcategory, Type, Status, Record


class RecordFilterForm(UserFormMixin, Form):
    """Форма для фильтрации записей."""

    start_date = DateField(
        required=False,
        widget=DateInput(attrs={"type": "date"}),
        label="Дата с"
    )
    end_date = DateField(
        required=False,
        widget=DateInput(attrs={"type": "date"}),
        label="Дата по"
    )
    status = ModelChoiceField(
        queryset=Status.objects.none(),
        required=False,
        empty_label="Все статусы"
    )
    type = ModelChoiceField(
        queryset=Type.objects.none(),
        required=False,
        empty_label="Все типы"
    )
    category = ModelChoiceField(
        queryset=Category.objects.none(),
        required=False,
        empty_label="Все категории"
    )
    subcategory = ModelChoiceField(
        queryset=Subcategory.objects.none(),
        required=False,
        empty_label="Все подкатегории"
    )

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')
        if start_date and end_date and start_date > end_date:
            raise ValidationError(
                "Дата начала не может быть позже даты окончания."
            )
        return cleaned_data

    def __init__(self, *args, user=None, **kwargs):
        """Метод для корректной динамической подгрузки формы."""
        super().__init__(*args, **kwargs)
        if user:
            self.fields['status'].queryset = self.user_queryset(Status, user)
            self.fields['type'].queryset = self.user_queryset(Type, user)
            self.fields['category'].queryset = self.user_queryset(
                Category, user
            )
            self.fields['subcategory'].queryset = self.user_queryset(
                Subcategory, user
            )


class RecordForm(UserFormMixin, ModelForm):
    """Форма для записей."""

    created_at = DateField(
        widget=DateInput(
            attrs={
                'type': 'date',
                'class': 'form-control',
            },
            format='%Y-%m-%d',
        ),
        required=False,
    )
    status = ModelChoiceField(
        required=False,
        queryset=Status.objects.none(),
        empty_label='Выберите статус',
        widget=Select(attrs={
            'class': 'form-control',
        })
    )
    type = ModelChoiceField(
        queryset=Type.objects.none(),
        empty_label='Выберите тип',
        widget=Select(attrs={
            'class': 'form-control',
        })
    )
    category = ModelChoiceField(
        queryset=Category.objects.none(),
        empty_label='Сначала выберите тип',
        widget=Select(attrs={
            'class': 'form-control',
            'id': 'id_category'
        })
    )
    subcategory = ModelChoiceField(
        queryset=Subcategory.objects.none(),
        empty_label='Сначала выберите тип',
        widget=Select(attrs={
            'class': 'form-control',
            'id': 'id_subcategory'
        })
    )
    amount = DecimalField(max_digits=10, decimal_places=2, min_value=0)
    comment = CharField(widget=Textarea, required=False)

    def __init__(self, *args, user=None, **kwargs):
        """Метод для корректной динамической подгрузки формы."""
        super().__init__(*args, **kwargs)
        if user:
            self.fields['status'].queryset = self.user_queryset(Status, user)
            self.fields['type'].queryset = self.user_queryset(Type, user)
        type_id = self.data.get('type')
        if type_id and user:
            self.fields['category'].queryset = Category.objects.filter(
                type_id=type_id,
                user=user
            )
        category_id = self.data.get('category')
        if category_id and user:
            self.fields['subcategory'].queryset = Subcategory.objects.filter(
                category_id=category_id,
                user=user
            )

    class Meta:
        model = Record
        fields = (
            'status',
            'type',
            'category',
            'subcategory',
            'amount',
            'comment',
            'created_at',
        )


class StatusForm(ModelForm):
    """Форма для статусов."""

    class Meta:
        model = Status
        fields = ('title', 'description')


class TypeForm(ModelForm):
    """Форма для типов."""

    class Meta:
        model = Type
        fields = ('title', 'description')


class CategoryForm(ModelForm):
    """Форма для категорий."""

    class Meta:
        model = Category
        fields = ('title', 'description')


class SubcategoryForm(ModelForm):
    """Форма для подкатегорий."""

    class Meta:
        model = Subcategory
        fields = ('title', 'description')
