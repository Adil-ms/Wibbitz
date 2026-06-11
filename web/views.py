import json

from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.http.response import HttpResponse

from web.models import Customers, Subscribers, Features, videoBlog, Testimonial, MarketingFeature, Product, Choices, Contact
from web.forms import ContactForm


def index(request):
    customers = Customers.objects.all()
    latest_customers = Customers.objects.all()[:4]
    features = Features.objects.all()
    video_blogs = videoBlog.objects.all()
    testimonial_features = Testimonial.objects.filter(is_featured=True)
    marketing_features = MarketingFeature.objects.all()
    products = Product.objects.all()
    choices = Choices.objects.all()
        
    form = ContactForm()

    context = {
        "customers": customers,
        "features": features,
        "video_blogs": video_blogs,
        "testimonial_features": testimonial_features,
        "marketing_features": marketing_features, 
        "products": products,
        "choices": choices,
        "form": form,
        "latest_customers": latest_customers,
    }
    return render(request, 'index.html', context=context)

def subscribe(request):
    email = request.POST.get('email')

    if not Subscribers.objects.filter(email=email).exists():

        Subscribers.objects.create(
            email=email,
        )

        response_data = {

            'title': 'Successfully subscribed!',
            'status': 'success',
            'message': 'You have successfully subscribed to our newsletter. Thank you for your interest!'
        }
    else:
        response_data = {
            "status": "error",
            "title": "Failed to subscribe",
            "message": "You are already subscribed to our newsletter. No need to register again."
        }
    return HttpResponse(json.dumps(response_data), content_type='application/json')

def contact(request):
    form = ContactForm(request.POST)
    if form.is_valid():
        form.save()










    # email = request.POST.get('email')
    # first_name = request.POST.get('first_name')
    # last_name = request.POST.get('last_name')
    # company = request.POST.get('company')
    # company_size = request.POST.get('company_size')
    # industry = request.POST.get('industry')
    # job_role = request.POST.get('job_role')
    # country = request.POST.get('country')
    # user_agreement = request.POST.get('user_agreement')

    # if not Contact.objects.filter(email=email).exists():

    #     Contact.objects.create(
    #         email=email,
    #         first_name=first_name,
    #         last_name=last_name,
    #         company=company,
    #         company_size=company_size,
    #         industry=industry,
    #         job_role=job_role,
    #         country=country,
    #         user_agreement=user_agreement,
    #     )

        response_data = {

            'title': 'Successfully subscribed!',
            'status': 'success',
            'message': 'You have successfully subscribed to our newsletter. Thank you for your interest!'
        }
    else:
        response_data = {
            "status": "error",
            "title": "Failed to subscribe",
            "message": "You are already subscribed to our newsletter. No need to register again."
        }
    return HttpResponse(json.dumps(response_data), content_type='application/json')

def product(request,pk):
    product = get_object_or_404(Product.objects.filter(pk=pk))

    customers = Customers.objects.filter(product=product)
    print(product)
    context = {    
        "product": product,
        "customers": customers,
    }
    return render(request, 'product.html', context=context)
