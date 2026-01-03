from django.urls import path


from . import views

urlpatterns = [
    path('', views.expences, name='expences'),
    path('addexpences/', views.addexpences, name='addexpences'),
    path('update-expence/<int:id>/', views.update_expence, name='update-expence'),
    path('delete-expence/<int:id>/', views.delete_expence, name='delete-expence'),
    path('export-csv/', views.export_csv, name='exportcsv'),
    path('export-xls/', views.export_excel, name='exportxls'),
]