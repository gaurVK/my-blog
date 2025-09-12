from django.shortcuts import render , get_object_or_404 
from .models import Post

#all_posts=[]
    

#def get_date(post):
 #   return post['date']
# Create your views here.


def starting_page(request):
    latest_posts=Post.objects.all().order_by("-date")[:3] # djando creates sql query
    #sorted_posts=sorted(all_posts, key=get_date)
    #latest_posts=sorted_posts[-2:]
    return render(request, 'blog/index.html',{ "posts":latest_posts})

def posts(request):
    all_posts=Post.objects.all().order_by("-date")
    #sorted_posts=sorted(all_posts, key=get_date, reverse=True)
    return render(request, 'blog/all-post.html',{
        "all_posts":all_posts
    })

def post_detail(request,slug):
    i_post=get_object_or_404(Post , slug=slug)
    # i_postnext=next(post for post in all_posts if post['slug']==slug)
    return render(request, 'blog/post-detail.html' ,{
        "post":i_post,
        "post_tags":i_post.tag.all()
    })
        