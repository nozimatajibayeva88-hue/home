from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest, HttpResponse
from .forms import AnnouncementForm, CategoryForm, CommentForm
from django.core.paginator import Paginator

from .models import Category, Announcement, Comment


def home (request: HttpRequest ):
    category = Category.objects.all()
    announcement = Announcement.objects.all()


    paginator = Paginator(announcement, 2)
    page = paginator.page(request.GET.get('page', 1)
                          )
    context = {
        'categories': category,
        'announcements': announcement
    }
    return render(request, 'main/home.html', context)


def announcement_by_category(request, announcement_id: int):
    category = Category.objects.get(pk=announcement_id)
    announcement = Announcement.objects.filter(category=category)
    context = {
        'categories': category,
        'announcement': announcement
    }
    return render(request, 'main/home.html')

def announcement_detail(request: HttpRequest, pk: int):
    brands = Category.objects.all()
    announcement = Announcement.objects.get(pk=pk)
    context = {
        'announcements': announcement,
        'brands': brands,
        'title': announcement.name
    }
    return render(request, 'main/announcement_detail.html', context)

def announcement_add(request: HttpRequest):
    if request.user.is_staff:
        if request.method == 'POST':
            form = AnnouncementForm(data=request.POST, files=request.FILES)
            if form.is_valid():
                form.save()
                return redirect('home')
        form = AnnouncementForm()
        context = {
            'form': form
        }
        return render(request, "main/add_announcement.html", context)
    else:
        return redirect('home', )


def update_announcement(request, pk:int):
    if request.user.is_staff:
        announcement = Announcement.objects.get(pk=pk)
        if request.method =='POST':
            form = AnnouncementForm(data=request.POST, files=request.FILES,instance=announcement)
            if form.is_valid():
                form.save()
                return redirect('main/announcement_detail', announcement_id=pk)
        form = AnnouncementForm(instance=announcement)
        context = {
            'form':form
        }
        return  render(request,'main/add_announcement.html', context)
    else:
        return redirect('home')




def delete_announcement(request, pk:int):
    if request.user.is_staff:
        announcement = Announcement.objects.get(pk=pk)
        if request.method == 'POST':
            announcement.delete()
            return redirect('get_started')
        context = {
           'announcement': announcement
        }
        return render(request,'main/announcement_delete.html',context)
    else:
        return redirect('home')


def add_category(request: HttpRequest):
    if request.user.is_staff:
        if request.method == "POST":
            form = CategoryForm(data=request.POST, files=request.FILES)
            if form.is_valid():
                form.save()
                return redirect('get_started')
        form = CategoryForm()
        context = {'form': form}
        return render(request, "main/add_category.html", context)
    else:
        return redirect('home')


def update_category(request: HttpRequest, pk: int):
    if request.user.is_staff:
        brand = Category.objects.get(pk=pk)
        if request.method == 'POST':
            form = CategoryForm(data=request.POST, files=request.FILES, instance=brand)
            if form.is_valid():
                form.save()
                return redirect('home')
        form = CategoryForm(instance=brand)
        context = {
            'form': form
        }
        return render(request, 'main/add_category.html', context)
    else:
        return redirect('home')


def delete_category(request: HttpRequest, pk: int):
    if request.user.is_staff:
        category = Category.objects.get(pk=pk)
        if request.method == 'POST':
            category.delete()
            return redirect('home')
        context = {
            'category': category
        }
        return render(request, 'main/category_delete.html', context)
    else:
        return redirect('home')


def create_comment(request: HttpRequest, annnouncement_id: int):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = CommentForm(data=request.POST)
            if form.is_valid():
                announcement =get_object_or_404(Announcement, id=annnouncement_id)
                comment =form.save(commit=False)
                comment.announcement = announcement
                comment.user = request.user
                comment.save()
            return redirect( 'detail', annnouncement_id=annnouncement_id)

        else:
            return redirect('home')

@login_required(login_url='home')
def update_comment(request: HttpRequest, comment_id: int):
    comment = get_object_or_404(Comment, id=comment_id)

    if comment.user == request.user or request.user.is_superuser:

        if request.method == 'POST':
            form = CommentForm(data=request.POST, instance=comment)
            if form.is_valid():
                updated_comment = form.save(commit=False)
                updated_comment.edited = True
                updated_comment.save()
                return redirect('announcement_detail', pk=comment.announcement.id)
        else:
            form = CommentForm(instance=comment)

        context = {
            'form': form
        }
        return render(request, 'main/update_comment.html', context)

    return redirect('home')

@login_required(login_url='home')
def delete_comment(request: HttpRequest, comment_id: int):
    comment = get_object_or_404(Comment, id=comment_id)
    announcement_id = comment.announcement.id

    if comment.user == request.user or request.user.is_superuser:
        comment.delete()

    return redirect('announcement_detail', pk=announcement_id)

@login_required(login_url='home')
def add_bookmark(request: HttpRequest, announcement_id: int):
    announcement = get_object_or_404(Announcement, pk=announcement_id)

    bookmark, created = CommentForm.objects.get_or_create(
        announcement=announcement,
        user=request.user
    )

    if not created:
        bookmark.delete()

    return redirect(request.META.get('HTTP_REFERER', 'home'))


print('dsfs')
