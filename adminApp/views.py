from django.shortcuts import render, redirect
from .models import *

def adminLogin(request):
    return render(request, 'adminLogin.html')

def adlog(request):
    try:
        email = request.GET['email']
        pwd = request.GET['pwd']

        a = adminModel.objects.get(email=email, pwd=pwd)
        x = { 'name': a.name, 'email': a.email, 'role': a.role, 'opt': a.opt }
        request.session['admin'] = x

        return redirect('/home/index')
    except:
        return redirect('/aec')

def addAdmin(request):
    if 'admin' in request.session:
        a = request.session['admin']
        if a['role'] == "superadmin":
            return render(request, 'adminAdd.html')
        else:
            return redirect('/aec')
    else:
        return redirect('/aec')

def adminCreate(request):
    if 'admin' in request.session:
        a = request.session['admin']
        if a['role'] == "superadmin":
            a = adminModel()
            a.name = request.GET['name']
            a.email = request.GET['email']
            a.pwd = request.GET['pwd']
            a.role = request.GET['role']
            a.opt = "about,contact,"
            a.save()

    return redirect('/aec')
        

def editPerms(request, id):
    if 'admin' in request.session:
        if request.session['admin']['role'] == "superadmin":
            a = adminModel.objects.get(id=id)
            return render(request, 'editPerm.html', { 'a': a })
        else:
            return redirect('/aec')
    else:
        return redirect('/aec')

# name, email, role, about, contact
# def edit(request):
#     try:
#         name = request.GET['name']
#         email = request.GET['email']
#         a = adminModel.objects.get(name=name, email=email)
#         if a.role == "superadmin":
#             return redirect('/aec')
#         # a.role = request.GET['role']
#         a.about = True if request.GET['role'] == "about" else False
#         a.contact = True if request.GET['role'] == "contact" else False
#         a.save()
#         return redirect('/aec')
#     except:
#         return redirect('/aec/editPerms')

def edit(request, id):
    if request.session['admin']['role'] == "superadmin":
        opt = ""
        if 'about' in request.GET:
            opt += "about,"
        if 'contact' in request.GET:
            opt += "contact,"

        a = adminModel.objects.get(id=id)
        a.name = request.GET['name']
        a.email = request.GET['email']
        # a.about = True if 'about' in request.GET else False
        # a.contact = True if 'contact' in request.GET else False
        a.opt = opt
        a.save()
        return redirect('/aec/admins')
    else:
        return redirect('/aec')

def admins(request):
    if 'admin' in request.session:
        a = adminModel.objects.all()
        return render(request, 'admins.html', { 'a': a })
    else:
        return redirect('/aec')
