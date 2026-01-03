import csv
import xlwt
import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import *
from django.contrib import messages
from django.core.paginator import Paginator
from .forms import AddExpencesForm


@login_required(login_url='/accounts/login/')
def expences(request):
    expence = Expense.objects.all()

    if search := request.GET.get('q', None):
        expence = expence.filter(
            Q(amount__icontains=search) |
            Q(category__name__icontains=search) |  
            Q(description__icontains=search) |
            Q(date__icontains=search)
        )

    paginator = Paginator(expence, 4)   
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    ctx = {
        'expences': page_obj,   
        'page_obj': page_obj,
        'search': search,       
    }
    return render(request, 'expences/expences.html', ctx)


        


@login_required(login_url='/accounts/login/')
def addexpences(request):
    if request.method == "POST":
        form = AddExpencesForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.owner = request.user   
            expense.save()
            messages.success(request, "Expence added successfully")
            return redirect('expences')  
    else:
        form = AddExpencesForm()

    return render(request, 'expences/addexpences.html',  {
        'form': form,
        'categories': Category.objects.all()
    })

@login_required(login_url='/accounts/login/')
def update_expence(request, id):
    expence = get_object_or_404(Expense, id=id)
    if request.method == "POST":
        form = AddExpencesForm(request.POST, instance=expence)
        if form.is_valid():
            form.save()
            messages.success(request, "Expence updated successfully")
            return redirect('expences')
    else:
        form = AddExpencesForm(instance=expence)

    return render(request, 'expences/updateexpence.html', {
        'form': form,
        'expence': expence,
    })

@login_required(login_url='/accounts/login/')
def delete_expence(request, id):
    expence = get_object_or_404(Expense, id=id)
    expence.delete()
    messages.success(request, "Expence deleted successfully")
    return redirect('expences')



import csv
import datetime
from django.http import HttpResponse
from .models import Expense

def export_csv(request):

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="Expenses_{datetime.datetime.now()}.csv"'

    writer = csv.writer(response)

    # Correct line (use parentheses)
    writer.writerow(['Amount', 'Description', 'Category', 'Date'])

    expenses = Expense.objects.filter(owner=request.user)

    for expense in expenses:
        writer.writerow([expense.amount, expense.description, expense.category, expense.date])

    return response



def export_excel(request):

    response = HttpResponse(content_type = 'application/ms-excel')
    response['Content-Disposition'] = f'attachment; filename="Expenses_{datetime.datetime.now()}.xls"'

    workbook = xlwt.Workbook(encoding='utf-8')
    worksheet = workbook.add_sheet('Expenses') 
    row_num = 0
    font_style = xlwt.XFStyle()
    font_style.font.bold = True

    columns = ['Amount', 'Description', 'Category', 'Date']
    
    for col_num in range(len(columns)):
        worksheet.write(row_num, col_num, columns[col_num], font_style)

    font_style = xlwt.XFStyle()

    rows = Expense.objects.filter(owner = request.user).values_list('amount', 'description', 'category', 'date')

    for row in rows:
        row_num+=1
        for col_num in range(len(row)):
            worksheet.write(row_num, col_num, row[col_num], font_style)

    workbook.save(response)
    return response
        
                         

