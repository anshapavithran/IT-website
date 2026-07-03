from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import JobSeekerApplication
from django.http import JsonResponse
from .models import ContactMessage
from .models import Events
from datetime import date
from .models import Products
from django.views.decorators.csrf import csrf_exempt
from .models import Blog
from .models import CareerApplication
from .models import Career
from .models import Service
from .models import Events
from django.contrib.auth import authenticate
import json
@api_view(["POST"])
def create_job_application(request):
    try:
        application = JobSeekerApplication.objects.create(
            first_name=request.data.get("first_name"),
            last_name=request.data.get("last_name"),
            phone_number=request.data.get("phone_number"),
            email=request.data.get("email"),
            place=request.data.get("place"),
            applicant_type=request.data.get("applicant_type", "Job Seeker"),
        )

        return Response(
            {
                "success": True,
                "message": "Application submitted successfully",
                "id": application.id,
            },
            status=status.HTTP_201_CREATED,
        )

    except Exception as e:
        return Response(
            {
                "success": False,
                "message": str(e),
            },
            status=status.HTTP_400_BAD_REQUEST,
        )

@csrf_exempt
def login_api(request):

    if request.method != "POST":
        return JsonResponse({
            "status": "error",
            "message": "Only POST method allowed"
        })

    try:
        data = json.loads(request.body)

        username = data.get("username")
        password = data.get("password")

        user = authenticate(
            username=username,
            password=password
        )

        print("Authenticated User:", user)

        if user is None:
            return JsonResponse({
                "status": "error",
                "message": "Invalid Username or Password"
            })

        if not user.is_superuser:
            return JsonResponse({
                "status": "error",
                "message": "Only superadmin can login"
            })

        return JsonResponse({
            "status": "success",
            "role": "superadmin",
            "user_id": user.id,
            "username": user.username,
        })

    except Exception as e:
        return JsonResponse({
            "status": "error",
            "message": str(e)
        })


@api_view(["GET"])
def view_job_seekers(request):

    seekers = JobSeekerApplication.objects.all().order_by("-id")

    data = []

    for s in seekers:
        data.append({
            "id": s.id,
            "first_name": s.first_name,
            "last_name": s.last_name,
            "phone_number": s.phone_number,
            "email": s.email,
            "place": s.place,
            "applicant_type": s.applicant_type,
            "created_at":  str(s.created_at),
        })

    return Response(data)


@api_view(["POST"])
def add_service(request):

    try:
        Service.objects.create(
            title=request.data.get("title"),
            description=request.data.get("description"),
            image=request.FILES.get("image")
        )

        return Response({
            "status": "success",
            "message": "Service Added"
        })

    except Exception as e:
        return Response({
            "status": "error",
            "message": str(e)
        })



@api_view(["POST"])
def add_product(request):

    try:
        Products.objects.create(
            title=request.data.get("title"),
            description=request.data.get("description"),
            image=request.FILES.get("image")
        )

        return Response({
            "status": "success",
            "message": "Product Added"
        })

    except Exception as e:
        return Response({
            "status": "error",
            "message": str(e)
        })

@api_view(["POST"])
def add_event(request):

    try:

        Events.objects.create(
            title=request.data.get("title"),
            description=request.data.get("description"),
            image=request.FILES.get("image")
        )

        return Response({
            "status": "success",
            "message": "Event Added Successfully"
        })

    except Exception as e:

        return Response({
            "status": "error",
            "message": str(e)
        })


@api_view(["GET"])
def get_services(request):
    services = Service.objects.all().order_by("-id")

    data = []

    for service in services:
        data.append({
            "id": service.id,
            "title": service.title,
            "description": service.description,
            "image": request.build_absolute_uri(service.image.url)
            if service.image else None
        })

    return Response(data)

def services_list(request):
    services = Service.objects.all().order_by("-id")

    data = []

    for service in services:
        data.append({
            "id": service.id,
            "title": service.title,
            "description": service.description,
            "image": service.image.url if service.image else "",
        })

    return JsonResponse(data, safe=False)


@csrf_exempt
def service_update(request, id):
    if request.method == "POST":

        service = Service.objects.get(id=id)

        service.title = request.POST.get("title")
        service.description = request.POST.get("description")

        if request.FILES.get("image"):
            service.image = request.FILES["image"]

        service.save()

        return JsonResponse({
            "status": "success"
        })


@csrf_exempt
def service_delete(request, id):
    if request.method == "DELETE":

        service = Service.objects.get(id=id)

        service.delete()

        return JsonResponse({
            "status": "success"
        })

def products_list(request):
    products = Products.objects.all().order_by("-id")

    data = []

    for product in products:
        data.append({
            "id": product.id,
            "title": product.title,
            "description": product.description,
            "image": product.image.url if product.image else "",
        })

    return JsonResponse(data, safe=False)


@csrf_exempt
def product_update(request, id):

    if request.method == "POST":

        product = Products.objects.get(id=id)

        product.title = request.POST.get("title")
        product.description = request.POST.get("description")

        if request.FILES.get("image"):
            product.image = request.FILES.get("image")

        product.save()

        return JsonResponse({
            "status": "success"
        })


@csrf_exempt
def product_delete(request, id):

    if request.method == "DELETE":

        product = Products.objects.get(id=id)

        product.delete()

        return JsonResponse({
            "status": "success"
        })


@csrf_exempt
def create_career(request):

    if request.method == "POST":

        data = json.loads(request.body)

        Career.objects.create(
            title=data.get("title"),
            description=data.get("description"),
            work_mode=data.get("work_mode"),
            last_date=data.get("last_date")
        )

        return JsonResponse({
            "status": "success"
        })

    return JsonResponse({
        "status": "failed"
    })

def career_list(request):

    careers = Career.objects.all().order_by("-id")

    data = []

    for career in careers:

        data.append({
            "id": career.id,
            "title": career.title,
            "description": career.description,
            "work_mode": career.work_mode,
            "last_date": str(career.last_date)
        })

    return JsonResponse(data, safe=False)

@csrf_exempt
def career_update(request, id):

    if request.method == "POST":

        career = Career.objects.get(id=id)

        data = json.loads(request.body)

        career.title = data.get("title")
        career.description = data.get("description")
        career.work_mode = data.get("work_mode")
        career.last_date = data.get("last_date")

        career.save()

        return JsonResponse({
            "status": "success"
        })

@csrf_exempt
def career_delete(request, id):

    if request.method == "DELETE":

        career = Career.objects.get(id=id)

        career.delete()

        return JsonResponse({
            "status": "success"
        })

def events_list(request):

    events = Events.objects.all().order_by("-id")

    data = []

    for event in events:

        data.append({
            "id": event.id,
            "title": event.title,
            "description": event.description,
            "image": event.image.url if event.image else "",
             "images": request.build_absolute_uri(event.image.url)
        })

    return JsonResponse(data, safe=False)

@csrf_exempt
def event_update(request, id):

    if request.method == "POST":

        event = Events.objects.get(id=id)

        event.title = request.POST.get("title")
        event.description = request.POST.get("description")

        if request.FILES.get("image"):
            event.image = request.FILES.get("image")

        event.save()

        return JsonResponse({
            "status": "success"
        })

@csrf_exempt
def event_delete(request, id):

    if request.method == "DELETE":

        event = Events.objects.get(id=id)

        event.delete()

        return JsonResponse({
            "status": "success"
        })

@api_view(["POST"])
def add_blog(request):

    try:

        Blog.objects.create(
            category=request.data.get("category"),
            date=request.data.get("date"),
            title=request.data.get("title"),
            description=request.data.get("description")
        )

        return Response({
            "status": "success",
            "message": "Blog Added Successfully"
        })

    except Exception as e:

        return Response({
            "status": "error",
            "message": str(e)
        })

def blogs_list(request):

    blogs = Blog.objects.all().order_by("-id")

    data = []

    for blog in blogs:

        data.append({
            "id": blog.id,
            "category": blog.category,
            "date": str(blog.date),
            "title": blog.title,
            "description": blog.description,
        })

    return JsonResponse(data, safe=False)


@csrf_exempt
def blog_update(request, id):

    if request.method == "POST":

        blog = Blog.objects.get(id=id)

        blog.category = request.POST.get("category")
        blog.date = request.POST.get("date")
        blog.title = request.POST.get("title")
        blog.description = request.POST.get("description")

        blog.save()

        return JsonResponse({
            "status": "success"
        })


@csrf_exempt
def blog_delete(request, id):

    if request.method == "DELETE":

        blog = Blog.objects.get(id=id)

        blog.delete()

        return JsonResponse({
            "status": "success"
        })

@api_view(["POST"])
def save_contact_message(request):

    try:

        ContactMessage.objects.create(
            name=request.data.get("name"),
            email=request.data.get("email"),
            subject=request.data.get("subject"),
            message=request.data.get("message")
        )

        return Response({
            "status": "success",
            "message": "Message Sent Successfully"
        })

    except Exception as e:

        return Response({
            "status": "error",
            "message": str(e)
        })

@api_view(["GET"])
def get_products(request):
    products = Products.objects.all()

    data = []

    for product in products:
        data.append({
            "id": product.id,
            "title": product.title,
            "description": product.description,
            "image": request.build_absolute_uri(product.image.url)
            if product.image else None,
        })

    return Response(data)

def active_careers(request):

    careers = Career.objects.filter(
        last_date__gte=date.today()
    ).order_by("-created_at")

    data = []

    for career in careers:
        data.append({
            "id": career.id,
            "title": career.title,
            "description": career.description,
            "work_mode": career.work_mode,
            "last_date": career.last_date.strftime("%Y-%m-%d"),
        })

    return JsonResponse(data, safe=False)
@csrf_exempt
def apply_career(request):

    if request.method == "POST":

        career_id = request.POST.get("career")

        full_name = request.POST.get("full_name")

        email = request.POST.get("email")

        phone = request.POST.get("phone")

        resume = request.FILES.get("resume")

        career = Career.objects.get(
            id=career_id
        )

        CareerApplication.objects.create(
            career=career,
            full_name=full_name,
            email=email,
            phone=phone,
            resume=resume
        )

        return JsonResponse({
            "status": True,
            "message": "Application Submitted Successfully"
        })

    return JsonResponse({
        "status": False
    })


def career_applications(request):

    applications = CareerApplication.objects.select_related(
        "career"
    ).order_by("-applied_at")

    data = []

    for app in applications:

        data.append({
            "id": app.id,
            "career": app.career.title,
            "full_name": app.full_name,
            "email": app.email,
            "phone": app.phone,
            "resume": request.build_absolute_uri(
                app.resume.url
            ) if app.resume else "",
             "applied_at":str(app.applied_at)
        })

    return JsonResponse(
        data,
        safe=False
    )

def contact_messages(request):

    messages = ContactMessage.objects.all().order_by("-created_at")

    data = []

    for msg in messages:
        data.append({
            "id": msg.id,
            "name": msg.name,
            "email": msg.email,
            "subject": msg.subject,
            "message": msg.message,
            "created_at": str(msg.created_at)
        })

    return JsonResponse(data, safe=False)