from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpResponseNotAllowed
from .forms import PersonForm, TodoForm
from .models import Todo, Person

# Create your views here.
def hello_world_view(request):
    return HttpResponse('Hello World')

def hello_python_view(request):
    return HttpResponse('Hello Python')

def hello_html_view(request):
    return render(request, 'todos/hello.html')

def hello_path(request, num1, num2):
    return HttpResponse(f'Sum is {num1 + num2}!')

def hello_query(request):
    return HttpResponse(f'Your query was {request.GET.get("q")}')

def special_view(request):
    return redirect('hello_html')

def post_example(request):
    if request.method !='POST':
        return HttpResponseNotAllowed('POST')
    
        
    form = PersonForm(request.POST)
    
    if form.is_valid():
        name = form.cleaned_data['name']
        age = form.cleaned_data['age']
        job = form.cleaned_data['job']

        return HttpResponse(f'You posted: {name}, {age}, {job}')

def submit_example(request):
    return render(request, 'todos/submit.html')

def submit_django_form(request):
    form = PersonForm()
    return render(request, 'todos/submit_django_form.html', {'form': form})

def template_view(request):
    context = {
        "name" : "Mike",
        "age" : 30,
        "skills": ["Python", "SQL", "Django", "Docker"]
    }

    return render(request, 'todos/template_demo.html', context)

def todos_view(request):
    if request.method == 'POST':
        form = TodoForm(request.POST)

        if form.is_valid():
            form.save()
            return HttpResponse('Todo successfully created')
    else:
        form = TodoForm()  # ✅ create empty form for GET

    todos = Todo.objects.all()

    return render(request, 'todos/todos.html', {
        'form': form,
        'todos': todos
    })

def person_details(request, person_id):
    person = Person.objects.filter(id=person_id)

    return render('todos/person_details.html', {'person':person})

def delete_todo(request, todo_id):
    todo = Todo.objects.filter(id=todo_id).first()
    todo.delete()

    return HttpResponse('Todo successfully deleted!')

def toggle_todo_done(request, todo_id):
    todo = Todo.objects.filter(id=todo_id).first()
    todo.done = not todo.done
    todo.save()

    return HttpResponse("Todo successfully updated!")