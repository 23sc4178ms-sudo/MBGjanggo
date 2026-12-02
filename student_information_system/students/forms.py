from django import forms

from .models import Student, Teacher


class StudentForm(forms.ModelForm):
    """ModelForm for creating and updating Student records."""

    class Meta:
        model = Student
        fields = [
            'student_id',
            'first_name',
            'last_name',
            'email',
            'course',
            'year_level',
        ]
        widgets = {
            'student_id': forms.TextInput(attrs={'placeholder': 'e.g. 2026-001'}),
            'first_name': forms.TextInput(attrs={'placeholder': 'First name'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Last name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'student@example.com'}),
            'year_level': forms.NumberInput(attrs={'min': 1, 'max': 4}),
        }

    def clean_student_id(self):
        student_id = self.cleaned_data['student_id'].strip()

        existing_student = Student.objects.filter(student_id__iexact=student_id)
        if self.instance.pk:
            existing_student = existing_student.exclude(pk=self.instance.pk)

        if existing_student.exists():
            raise forms.ValidationError(
                'This student ID is already registered.'
            )

        return student_id

    def clean_first_name(self):
        return self.cleaned_data['first_name'].strip()

    def clean_last_name(self):
        return self.cleaned_data['last_name'].strip()

    def clean_email(self):
        return self.cleaned_data['email'].strip().lower()

    def clean_year_level(self):
        year_level = self.cleaned_data['year_level']

        if year_level < 1 or year_level > 4:
            raise forms.ValidationError(
                'Year level must be between 1 and 4.'
            )

        return year_level


class TeacherForm(forms.ModelForm):
    """ModelForm for creating and updating Teacher records."""

    class Meta:
        model = Teacher
        fields = [
            'employee_id',
            'first_name',
            'last_name',
            'email',
            'department',
            'position',
        ]
        widgets = {
            'employee_id': forms.TextInput(attrs={'placeholder': 'e.g. EMP-001'}),
            'first_name': forms.TextInput(attrs={'placeholder': 'First name'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Last name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'teacher@example.com'}),
            'department': forms.TextInput(attrs={'placeholder': 'e.g. College of Computer Studies'}),
            'position': forms.TextInput(attrs={'placeholder': 'e.g. Instructor'}),
        }

    def clean_employee_id(self):
        employee_id = self.cleaned_data['employee_id'].strip()

        existing_teacher = Teacher.objects.filter(employee_id__iexact=employee_id)
        if self.instance.pk:
            existing_teacher = existing_teacher.exclude(pk=self.instance.pk)

        if existing_teacher.exists():
            raise forms.ValidationError(
                'This employee ID is already registered.'
            )

        return employee_id

    def clean_first_name(self):
        return self.cleaned_data['first_name'].strip()

    def clean_last_name(self):
        return self.cleaned_data['last_name'].strip()

    def clean_email(self):
        return self.cleaned_data['email'].strip().lower()

    def clean_department(self):
        return self.cleaned_data['department'].strip()

    def clean_position(self):
        return self.cleaned_data['position'].strip()
