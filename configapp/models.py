from django.db import models

class Category(models.Model):
    category_name = models.CharField(max_length = 64)


    def __str__(self):
        return self.category_name


class News(models.Model):
    title = models.CharField(max_length = 64)
    content = models.TextField()
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    photo = models.ImageField(upload_to='photos/%y/%m/%d',blank=True,null=True)
    bool = models.BooleanField(default=False)
    categories = models.ManyToManyField(Category,related_name='news')


    def __str__(self):
        return self.title


class Comment(models.Model):
    content = models.TextField()
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    news = models.ForeignKey(News,on_delete=models.CASCADE,related_name='comments')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.content