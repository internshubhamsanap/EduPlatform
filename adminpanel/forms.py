from django import forms
from courses.models import (
    Standard,
    Subject,
    Chapter,
    StudyMaterial,
    MockTest
)

# =========================
# STANDARD FORM
# =========================
class StandardForm(forms.ModelForm):
    class Meta:
        model = Standard
        fields = '__all__'


# =========================
# SUBJECT FORM
# =========================
class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = '__all__'


# =========================
# 🔥 CUSTOM LABELS START HERE
# =========================

class SubjectChoiceField(forms.ModelChoiceField):
    def label_from_instance(self, obj):
        return f"{obj.standard.name} → {obj.name}"


class ChapterChoiceField(forms.ModelChoiceField):
    def label_from_instance(self, obj):
        return f"{obj.subject.standard.name} → {obj.subject.name} → {obj.title}"


# =========================
# CHAPTER FORM
# =========================
class ChapterForm(forms.ModelForm):

    subject = SubjectChoiceField(
        queryset=Subject.objects.select_related('standard')
    )

    class Meta:
        model = Chapter
        fields = '__all__'


# =========================
# STUDY MATERIAL FORM
# =========================
class StudyMaterialForm(forms.ModelForm):

    chapter = ChapterChoiceField(
        queryset=Chapter.objects.select_related('subject__standard')
    )

    class Meta:
        model = StudyMaterial
        fields = '__all__'


# =========================
# MOCK TEST FORM
# =========================
class MockTestForm(forms.ModelForm):

    subject = SubjectChoiceField(
        queryset=Subject.objects.select_related('standard')
    )

    class Meta:
        model = MockTest
        fields = '__all__'