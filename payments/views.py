import razorpay

from django.conf import settings

from django.shortcuts import render, get_object_or_404

from courses.models import StudyMaterial, MockTest, TestSeries

from courses.models import StudyMaterial, MockTest, TestSeries, Subject

from .models import Purchase

def buy_material(request, id, type):

    client = razorpay.Client(

        auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)

    )

    # GET ITEM
    if type == "study_material":

        item = get_object_or_404(StudyMaterial, id=id)

    elif type == "mock_test":

        item = get_object_or_404(MockTest, id=id)

    elif type == "test_series":

        item = get_object_or_404(TestSeries, id=id)

    elif type == "subject":        # ADD THIS

        item = get_object_or_404(Subject, id=id)

    else:

        return redirect("/")

    amount = item.price * 100

    payment = client.order.create({

        "amount": amount,

        "currency": "INR",

        "payment_capture": "1"

    })

    context = {

        "item": item,

        "payment": payment,

        "type": type,

        "key": settings.RAZORPAY_KEY_ID

    }

    return render(request, "payment.html", context)
from django.contrib.auth.decorators import login_required

@login_required(login_url='/accounts/login/')
def payment_success(request):

    if request.method == "POST":

        material_id = request.POST.get("material_id")

        material_type = request.POST.get("type")

        payment_id = request.POST.get("razorpay_payment_id")

        amount = request.POST.get("amount")

        Purchase.objects.create(

            user=request.user,

            material_id=material_id,

            material_type=material_type,

            amount=amount,

            payment_id=payment_id

        )

    return render(request, "payment_success.html")

#########################################################################################


