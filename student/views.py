from django.shortcuts import render,redirect, get_object_or_404
from . models import Student,Feedback
from . forms import StudentForm
from django.contrib import messages
from .serializers import FeedbakSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response

# Create your views here.
def home(request):
    return render(request,'home.html')

def student_list(request):
    stud_list = Student.objects.all()
    return render(request,'student_list.html',context={'students':stud_list})

def student_add(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'Student added Successfully')
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request,'student_form.html',context={'form':form})

def add_feedback(request,id):
    stud = get_object_or_404(Student,id=id)
    print("stud",stud)
    if request.method == 'POST':
        comment = request.POST.get('comment')
        rating = request.POST.get('rating')
        if comment or rating:
        
            Feedback.objects.create(
                    student=stud,
                    comments=comment,
                    rating= rating
                )
            messages.success(request,'Feedback added Successfully')
            return redirect('home')

    return render(request,'add_feedback.html')

def feedback(request):
    studs = Student.objects.all()
    total_studs = len(studs)
    feedback = Feedback.objects.all()
    rate = 0
    rate_less = []
    for f in feedback:
        rate += f.rating
        if f.rating <=2:
            rate_less.append(f.student)

    total_rating = total_studs * 5
    avg_rating = (rate/total_rating)*10
    return render(request,'feedback.html',
                  context={'feedback':feedback,"number":total_studs,"avg_rating":int(avg_rating),'rate_less':rate_less})

@api_view(['GET'])
def feedback_ser(request):
    if request.method == 'GET':
        fb = Feedback.objects.all()
        serializer = FeedbakSerializer(fb, many=True)
        return Response(serializer.data)