from django.shortcuts import render,redirect
from django.http import HttpResponse,JsonResponse
from blog.models import blogModel
from blog.forms import BlogForm
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth.models import User
from blog.models import commentModel

# Create your views here.

def blogPage(request):

    allblogposts = blogModel.objects.all().order_by('-blogUpdatedTime')

    context  = {
        "allblogposts" : allblogposts
    }
    if request.user.is_authenticated:
         return render(request, 'blog/blogPage.html', context)
    else:
        messages.warning(request, "Require Login Account to access this page")
        return render(request, 'home/home.html')
   

def blogSearch(request):
    query = request.GET["query"]
    
    # allblogposts = blogModel.objects.filter(blogTitle__icontains= query)
    allblogposts = blogModel.objects.filter( Q(blogTitle__icontains=query) | Q(blogContent__icontains=query) | Q(blogAuthor__icontains=query))

    context = {
        'allblogposts' : allblogposts, 
        'query': query
    }
    return render(request, 'blog/blogSearch.html', context)

def blogCreate(request):
    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            messages.success(request, "Blog created successfully")
        else:
            return JsonResponse(form.errors)

    return redirect('blog')

def blogPosts(request, blogId):

    blogposts = blogModel.objects.get(blogId = blogId)

     # filter comments logic
    sortValue = request.GET.get('sort')
    if sortValue=='newest':
        comments = commentModel.objects.filter(commentBlog = blogposts, commentParent__isnull=True).order_by('-commentUpdatedTime')
    else:
        comments = commentModel.objects.filter(commentBlog = blogposts, commentParent__isnull=True).order_by('commentUpdatedTime')

    replyComments = commentModel.objects.filter(commentBlog = blogposts,commentParent__isnull=False)
    replydict = {}

    for reply in replyComments:
        parent_id = reply.commentParent.commentId

        if parent_id not in replydict:
            replydict[parent_id] = []

        replydict[parent_id].append(reply)

    # count no of comments
    commentCount = commentModel.objects.filter(commentBlog = blogposts, commentParent__isnull=True).count()
    replyCount = replyComments = commentModel.objects.filter(commentBlog = blogposts,commentParent__isnull=False).count()
    finalCount = commentCount + replyCount

    context  = {
        "blogposts" : blogposts,
        "comments": comments,
        "replydict": replydict,
        'finalCount': finalCount
    }
  
    return render(request, 'blog/blogPosts.html', context)
   
    

def blogComment(request):
    if request.method =='POST':
        commentContent = request.POST.get("commentContent")
        commentUser  = request.user
        blogId = request.POST.get('blogId')
        commentBlog = blogModel.objects.get(blogId = blogId)
        parentCommentId = request.POST.get('parentCommentId')

        if parentCommentId != "None":
            commentParent = commentModel.objects.get(commentId=parentCommentId)
            comment = commentModel(commentContent=commentContent, commentUser=commentUser, commentBlog=commentBlog,commentParent=commentParent)
            comment.save()
            messages.success(request,"Your reply Comment posted successfully")
        else:
            comment = commentModel(commentContent=commentContent, commentUser=commentUser, commentBlog=commentBlog)
            comment.save()
            messages.success(request,"Your Comment posted successfully")

        return redirect('blogPosts', blogId = blogId)

        

    
