from django.shortcuts import render
from .models import Task
# Create your views here.
from django.views import View
from django.shortcuts import redirect
from .forms import TaskForm
class IndexView(View):
  def get(self, request):
    todo_list = Task.objects.all()
    context = {'todo_list':todo_list}
    return render(request, 'mytodo/index.html', context)
index = IndexView.as_view()

class AddView(View):
  def get(self, request):
    form = TaskForm()
    return render(request, "mytodo/add.html", context={'form':form})
  
  def post(self, request, *args, **kwargs):
    form = TaskForm(request.POST)
    is_valid = form.is_valid()
    if is_valid:
      form.save()
      return redirect('/')
    return render(request, "mytodo/add.html", {'form': form})
add = AddView.as_view()

class Update_task_complete(View):
    def post(self, request, *args, **kwargs):
        task_id = request.POST.get('task_id')
        task = Task.objects.get(id=task_id)
        task.complete = not task.complete
        task.save()
        return redirect('/')
      
class EditView(View):
    def get(self, request, id):
        task = Task.objects.get(id=id)
        form = TaskForm(instance=task)
        return render(request, "mytodo/edit.html", {"form": form, "task_id": id})

    def post(self, request, id):
        task = Task.objects.get(id=id)
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('/')
        return render(request, "mytodo/edit.html", {"form": form, "task_id": id})
      
class DeleteView(View):
    def post(self, request, *args, **kwargs):
        task_id = request.POST.get('task_id')
        task = Task.objects.get(id=task_id)
        task.delete()
        return redirect('/')
      
delete = DeleteView.as_view()
update_task_complete = Update_task_complete.as_view()
edit = EditView.as_view()







