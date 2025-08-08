from account.models import User
from .models import *
from orders.models import *
from django.shortcuts import render, get_object_or_404


def user_info(request):
    user = request.user
    return {'user_info': user}

def agent(request):
    agent=User.objects.filter(is_delivery_agent=True)
    return{'agent':agent}


def company(request):
    user = ContactDetail.objects.first()
    return {'company': user}


# def order(request):
#     order= None
#     if request.user.is_admin:
#         order = Order.objects.all().order_by("-id")
#     else:
#         order =Order.objects.exclude(order_status='pending').order_by("-id")
#     return { 'orders' : order[0:8] }


