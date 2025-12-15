from django.shortcuts import render, redirect
from django.views.generic.edit import CreateView
from django.urls import reverse_lazy
from django.contrib import messages
from .forms import BbForm
from .models import Bb, Rubric
from django.views.generic import DetailView


def index(request):
    bbs = Bb.objects.all()
    rubrics = Rubric.objects.all()
    context = {'bbs': bbs, 'rubrics': rubrics}
    return render(request, 'bboard/index.html', context)

def add_and_save(request):
    if request.method == 'POST':
        form = BbForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Объявление успешно добавлено!')
            return redirect('bboard:index')
    else:
        form = BbForm()
    rubrics = Rubric.objects.all()
    return render(request, 'bboard/bb_add.html', {'form': form, 'rubrics': rubrics})


def by_rubric(request, rubric_id):
    # Страница объявлений по рубрике
    bbs = Bb.objects.filter(rubric=rubric_id)
    rubrics = Rubric.objects.all()
    current_rubric = Rubric.objects.get(pk=rubric_id)

    context = {
        'bbs': bbs,
        'rubrics': rubrics,
        'current_rubric': current_rubric,
        'form': BbForm(),  # тоже добавляем форму
    }
    return render(request, 'bboard/rubric_bbs.html', context)


class BbCreateView(CreateView):
    template_name = 'bboard/bb_create.html'
    form_class = BbForm
    success_url = reverse_lazy('index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rubrics'] = Rubric.objects.all()
        return context

    def form_valid(self, form):
        messages.success(self.request, 'Объявление успешно добавлено!')
        return super().form_valid(form)

class BbDetailView(DetailView):
    model = Bb
    template_name = 'bboard/bb_detail.html'
    context_object_name = 'bb'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from .models import Rubric
        context['rubrics'] = Rubric.objects.all()
        return context