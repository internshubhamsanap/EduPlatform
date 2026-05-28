from django.contrib import admin

from .models import (
    Standard,
    Subject,
    Chapter,
    StudyMaterial,
    MockTest,
    Question,
    Result,
    TestSeries
)

# BASIC MODELS
admin.site.register(Standard)
admin.site.register(Subject)
admin.site.register(Chapter)
admin.site.register(StudyMaterial)
admin.site.register(TestSeries)
admin.site.register(Result)

# QUESTION INLINE INSIDE MOCK TEST
class QuestionInline(admin.TabularInline):

    model = Question

    extra = 1


# MOCK TEST ADMIN
class MockTestAdmin(admin.ModelAdmin):

    inlines = [QuestionInline]


admin.site.register(MockTest, MockTestAdmin)