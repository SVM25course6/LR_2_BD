from django.shortcuts import render, redirect
from django.views.generic.edit import CreateView
from django.urls import reverse_lazy
from django.contrib import messages
from .forms import BbForm
from .models import Bb, Rubric


def index(request):
    # Если форма отправлена методом POST
    if request.method == 'POST':
        form = BbForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Объявление успешно добавлено!')
            return redirect('index')
    else:
        form = BbForm()

    # Получаем все объявления и рубрики
    bbs = Bb.objects.order_by('-published')
    rubrics = Rubric.objects.all()

    context = {
        'bbs': bbs,
        'rubrics': rubrics,
        'form': form,
    }
    return render(request, 'bboard/index.html', context)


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