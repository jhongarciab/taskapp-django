from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User
from django.db import IntegrityError
from django.http import HttpResponseNotAllowed
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import TaskForm
from .models import Task


def home(request):
    return render(request, "home.html")


def signup(request):
    if request.method == "GET":
        return render(request, "signup.html", {"form": UserCreationForm})

    if request.POST.get("password1") != request.POST.get("password2"):
        return render(
            request,
            "signup.html",
            {"form": UserCreationForm, "error": "Contraseñas no coinciden"},
        )

    try:
        user = User.objects.create_user(
            username=request.POST.get("username", ""),
            password=request.POST.get("password1", ""),
        )
        user.save()
    except IntegrityError:
        return render(
            request,
            "signup.html",
            {"form": UserCreationForm, "error": "El usuario ya existe"},
        )

    login(request, user)
    return redirect("task")


def signin(request):
    if request.method == "GET":
        return render(request, "signin.html", {"form": AuthenticationForm})

    user = authenticate(
        request,
        username=request.POST.get("username", ""),
        password=request.POST.get("password", ""),
    )
    if user is None:
        return render(
            request,
            "signin.html",
            {"form": AuthenticationForm, "error": "Usuario o contraseña incorrecto"},
        )

    login(request, user)
    return redirect("task")


@login_required
def task(request):
    pending_tasks = Task.objects.filter(
        user=request.user,
        datecompleted__isnull=True,
    ).order_by("-created")
    return render(request, "task.html", {"task": pending_tasks})


@login_required
def task_completed(request):
    completed_tasks = Task.objects.filter(
        user=request.user,
        datecompleted__isnull=False,
    ).order_by("-datecompleted")
    return render(request, "completed_task.html", {"task": completed_tasks})


@login_required
def create_task(request):
    if request.method == "GET":
        return render(request, "create_task.html", {"form": TaskForm})

    form = TaskForm(request.POST)
    if form.is_valid():
        new_task = form.save(commit=False)
        new_task.user = request.user
        new_task.save()
        return redirect("task")

    return render(
        request,
        "create_task.html",
        {"form": form, "error": "Información no válida"},
    )


@login_required
def task_detail(request, task_id):
    task_obj = get_object_or_404(Task, pk=task_id, user=request.user)

    if request.method == "GET":
        form = TaskForm(instance=task_obj)
        return render(
            request,
            "task_detail.html",
            {
                "task": task_obj,
                "form": form,
            },
        )

    form = TaskForm(request.POST, instance=task_obj)
    if form.is_valid():
        form.save()
        return redirect("task")

    return render(
        request,
        "task_detail.html",
        {
            "task": task_obj,
            "form": form,
            "error": "Error al actualizar tarea",
        },
    )


@login_required
@require_POST
def complete_task(request, task_id):
    task_obj = get_object_or_404(Task, pk=task_id, user=request.user)
    task_obj.datecompleted = timezone.now()
    task_obj.save(update_fields=["datecompleted"])
    return redirect("task")


@login_required
@require_POST
def delete_task(request, task_id):
    task_obj = get_object_or_404(Task, pk=task_id, user=request.user)
    task_obj.delete()
    return redirect("task")


@login_required
def signout(request):
    if request.method not in {"GET", "POST"}:
        return HttpResponseNotAllowed(["GET", "POST"])

    logout(request)
    return redirect("home")
