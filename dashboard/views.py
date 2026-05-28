from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

from payments.models import Purchase


def dashboard_home(request):

    purchases = Purchase.objects.filter(user=request.user)

    return render(request,'dashboard.html',{

    'purchases':purchases

    })


from payments.models import Purchase

from courses.models import StudyMaterial

from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from django.contrib.auth.decorators import login_required
from courses.models import Result
