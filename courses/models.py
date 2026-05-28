from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL


# CLASS (Standard)
class Standard(models.Model):

    name = models.CharField(max_length=50)

    description = models.TextField(blank=True)

    def __str__(self):

        return self.name

class Subject(models.Model):

    standard = models.ForeignKey(Standard, on_delete=models.CASCADE)

    name = models.CharField(max_length=200)

    # ADD THESE 2 FIELDS
    is_premium = models.BooleanField(default=False)

    price = models.IntegerField(default=0)

    def __str__(self):

        return self.name

# CHAPTER (now connected to Subject)
class Chapter(models.Model):

    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    def __str__(self):

        return self.title


# STUDY MATERIAL (Information)
class StudyMaterial(models.Model):

    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    content = models.TextField()

    pdf = models.FileField(upload_to="study_material/", blank=True)

    is_premium = models.BooleanField(default=False)

    price = models.IntegerField(default=0)

    def __str__(self):

        return self.title


# MOCK TEST



# TEST SERIES










    #######################################################################################################





# MOCK TEST WITH STRUCTURE
from django.utils import timezone

class MockTest(models.Model):

    title = models.CharField(max_length=200)

    subject = models.ForeignKey(Subject,on_delete=models.CASCADE)

    duration = models.IntegerField(help_text="minutes")

    start_time = models.DateTimeField(null=True,blank=True)

    end_time = models.DateTimeField(null=True,blank=True)

    is_premium = models.BooleanField(default=False)

    price = models.IntegerField(default=0)

    def __str__(self):

        return self.title



# QUESTIONS OF MOCK TEST
class Question(models.Model):

    test = models.ForeignKey(MockTest,on_delete=models.CASCADE)

    question = models.TextField()

    option1 = models.CharField(max_length=300)

    option2 = models.CharField(max_length=300)

    option3 = models.CharField(max_length=300)

    option4 = models.CharField(max_length=300)

    correct_option = models.IntegerField()

    def __str__(self):

        return self.question



# RESULT OF TEST
from django.conf import settings

class Result(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    test = models.ForeignKey(
        MockTest,
        on_delete=models.CASCADE
    )

    score = models.IntegerField()

    total = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return f"{self.user} - {self.test}"



# TEST SERIES STRUCTURE
class TestSeries(models.Model):

    standard = models.ForeignKey(Standard,on_delete=models.CASCADE)

    subject = models.ForeignKey(Subject,on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    file = models.FileField(upload_to="test_series/")

    is_premium = models.BooleanField(default=False)

    price = models.IntegerField(default=0)

    def __str__(self):

        return self.title