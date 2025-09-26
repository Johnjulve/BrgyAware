from django.urls import path

from . import views


urlpatterns = [
    path('', views.report_list, name='report_list'),
    path('submit/', views.submit_report, name='submit_report'),
    path('map/', views.map_view, name='map_view'),
    path('api/reports.json', views.reports_json, name='reports_json'),
    path('reports/', views.reports_section, name='reports_section'),
]


