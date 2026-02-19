from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class blogModel(models.Model):

    blogId = models.AutoField(primary_key=True)
    blogAuthor = models.CharField(max_length=30)
    blogTitle  = models.CharField(max_length=100)
    blogContent  = models.TextField()
    blogUpdatedTime = models.DateTimeField(auto_now=True)
    blogImage = models.ImageField(upload_to='blog/image/', null=True, blank=True)


    def __str__(self):
        return f" {self.blogTitle} - Blog By {self.blogAuthor} at {self.blogUpdatedTime}"
    
class commentModel(models.Model):
    commentId = models.AutoField(primary_key=True)
    commentContent = models.CharField()
    commentUser  = models.ForeignKey(User, on_delete=models.CASCADE)
    commentBlog  = models.ForeignKey(blogModel, on_delete=models.CASCADE)
    commentParent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True)
    commentUpdatedTime = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Commented by {self.commentUser}"

