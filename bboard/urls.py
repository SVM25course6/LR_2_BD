from django.urls import path
from .views import index, by_rubric, BbCreateView, BbDetailView

app_name = 'bboard'

urlpatterns = [
    path('', index, name='index'),
    path('add/', BbCreateView.as_view(), name='add'),
    path('<int:rubric_id>/', by_rubric, name='by_rubric'),
    path('detail/<int:pk>/', BbDetailView.as_view(), name='bb_detail'),
]