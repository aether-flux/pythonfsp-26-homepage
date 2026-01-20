from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import *

def home(request):
    if 'admin' in request.session:
        return render(request, 'index.html')
    else:
        return redirect('/aec/')

def about(request):
    if 'admin' in request.session:
        f = aboutTable.objects.all()
        return render(request, 'about.html', { 'f': f })
    else:
        return redirect('/aec/')

def aboutupd(request):
    if 'admin' in request.session:
        # a = request.session['admin']
        # if "about," in a['opt']:
        return render(request, 'aboutForm.html')
        # else:
        #     return redirect('/aec/')
    else:
        return redirect('/aec/')

def contact(request):
    if 'admin' in request.session:
        r = reviews.objects.all()
        return render(request, 'contact.html', { 'r': r })
    else:
        return redirect('/aec/')

def contactForm(request):
    if 'admin' in request.session:
        # a = request.session['admin']
        # if 'contact,' in a['opt']:
        return render(request, 'contactForm.html')
        # else:
        #     return redirect('/aec/')
    else:
        return redirect('/aec/')

def register(request):
    if 'admin' in request.session:
        return render(request, 'register.html')
    else:
        return redirect('/aec/')


def updateAbout(request):
    if 'admin' in request.session:
        a = request.session['admin']
        if "about," in a['opt']:
            f = aboutTable()
            f.heading = request.GET['heading']
            f.description = request.GET['description']
            f.save()
            return redirect('/home/about')
        else:
            return redirect('/aec/')
    else:
        return redirect('/aec/')

def reviewSubmit(request):
    if 'admin' in request.session:
        a = request.session['admin']
        if 'contact,' in a['opt']:
            r = reviews()
            r.name = request.GET['name']
            r.review = request.GET['review']
            r.save()
            return redirect('/home/contact')
        else:
            return redirect('/aec/')
    else:
        return redirect('/aec/')

def registerStudent(request):
    if 'admin' in request.session:
        s = student()
        s.name = request.GET['name']
        s.dept = request.GET['dept']
        s.address = request.GET['address']
        s.pincode = request.GET['pincode']
        s.city = request.GET['city']
        s.state = request.GET['state']
        s.phno = request.GET['phno']
        s.email = request.GET['email']
        s.save()

        return redirect('/home/register')
    else:
        return redirect('/aec/')

def students(request):
    if 'admin' in request.session:
        s = student.objects.all()
        return render(request, 'studentList.html', { 's': s })
    else:
        return redirect('/aec')

def dele(request, id):
    if 'admin' in request.session:
        s = student.objects.get(id=id)
        s.delete()
        return redirect('/home/students')
    else:
        return redirect('/aec')

def edit(request, id):
    if 'admin' in request.session:
        s = student.objects.get(id=id)
        return render(request, 'editStudent.html', { 's': s })
    else:
        return redirect('/aec')

def upd(request, id):
    if 'admin' in request.session:
        s = student.objects.get(id=id)
        s.name = request.GET['name']
        s.dept = request.GET['dept']
        s.address = request.GET['address']
        s.pincode = request.GET['pincode']
        s.city = request.GET['city']
        s.state = request.GET['state']
        s.phno = request.GET['phno']
        s.email = request.GET['email']
        s.save()

        return redirect('/home/students')
    else:
        return redirect('/aec')

def tempHome(request):
    if 'admin' in request.session:
        return render(request, 'tempHome.html')
    else:
        return redirect('/aec')

def search(request):
    if 'admin' in request.session:
        try:
            # if 's1' not in request.GET and 's2' not in request.GET:
            #     s = student.objects.all()
            #
            # if 's1' in request.GET:
            #     srch = request.GET['s1']
            #     s = student.objects.filter(dept=srch).values()
            # else:
            #     s = student.objects.all()

            s1 = request.GET['s1']
            s2 = request.GET['s2']
            s = student.objects.filter(dept=s1, city=s2)
            return render(request, 'studentList.html', { 's': s })
        except:
            s = student.objects.all()
            return render(request, 'studentList.html', { 's': s })
    else:
        return redirect('/aec')

def ser(request):
    if 'admin' in request.session:
        srch = request.GET['s1']
        s = student.objects.filter(dept=srch).values()
        return render(request, 'search.html', { 's': s })
    else:
        return redirect('/aec')

def logout(request):
    request.session.pop('admin', None)
    return redirect('/aec')
