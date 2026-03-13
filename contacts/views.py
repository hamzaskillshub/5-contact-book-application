# contacts/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Contact_model
from .forms import Contact_modelForm
from django.contrib import messages
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from django.http import HttpResponseRedirect

@login_required
def contact_list(request):

    search_query = request.GET.get("q","")

    contacts = Contact_model.objects.filter(user=request.user)

    if search_query:
        contacts = contacts.filter(name__icontains=search_query)

    paginator = Paginator(contacts, 5)  # 5contacts per page
    page_number = request.GET.get("page")
    contacts = paginator.get_page(page_number)

    context = {
        "contacts": contacts,
        "search_query": search_query
    }

    return render(request,"contacts/contact_list.html",context)

# 2. Create a new contact
@login_required
def contact_create(request):

    if request.method == "POST":
        form = Contact_modelForm(request.POST)

        if form.is_valid():
            contact = form.save(commit=False)
            contact.user = request.user
            contact.save()

            messages.success(request,"Contact created!")
            return redirect("contacts:contact_list")

    else:
        form = Contact_modelForm()

    return render(request,"contacts/contact_form.html",{"form":form})

# 3 Update a contact
@login_required
def contact_update(request, pk):
    contact = get_object_or_404(Contact_model, pk=pk)
    if request.method == "POST":
        form = Contact_modelForm(request.POST, instance=contact)
        if form.is_valid():
            form.save()
            messages.success(request, "Contact updated successfully!")
            return redirect("contacts:contact_list")
    else:
        form = Contact_modelForm(instance=contact)
    
    context = {
        "form": form,
        "contact": contact
    }
    return render(request, "contacts/contact_form.html", context)

# 4️⃣ Delete a contact
@login_required
def contact_delete(request, pk):
    contact = get_object_or_404(Contact_model, pk=pk)
    if request.method == "POST":
        contact.delete()
        messages.success(request, "Contact deleted successfully!")
        return redirect("contacts:contact_list")
    context = {
        "contact": contact
    }
    return render(request, "contacts/contact_confirm_delete.html", context)






# ---------- Login View ----------
def user_login(request):
    if request.user.is_authenticated:
        return redirect("contacts:contact_list")  # already logged in

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome, {user.username}!")
            return redirect("contacts:contact_list")
        messages.error(request, "Invalid username or password")
    else:
        form = AuthenticationForm()
    return render(request, "contacts/login.html", {"form": form})


# ---------- Register View ----------
def register(request):
    if request.user.is_authenticated:
        return redirect("contacts:contact_list")  # already logged in

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully!")
            return redirect("login")
    else:
        form = RegisterForm()
    return render(request, "contacts/register.html", {"form": form})

# ---------- Logout View ----------
def user_logout(request):
    logout(request)
    messages.success(request, "Logged out successfully!")
    return redirect("login")