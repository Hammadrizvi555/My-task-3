from django.http import JsonResponse
from .models import Post
from django.views.decorators.csrf import csrf_exempt
import json

def home(request):
    return JsonResponse({"message": "Blog API is working!"})

def get_posts(request):
    posts = Post.objects.all()
    data = []
    for post in posts:
        data.append({
            "id": post.id,
            "title": post.title,
            "content": post.content,
            "created_at": str(post.created_at),
            "updated_at": str(post.updated_at),
        })
    return JsonResponse(data, safe=False)

def get_post(request, id):
    try:
        post = Post.objects.get(id=id)
        data = {
            "id": post.id,
            "title": post.title,
            "content": post.content,
            "created_at": str(post.created_at),
            "updated_at": str(post.updated_at),
        }
        return JsonResponse(data)
    except Post.DoesNotExist:
        return JsonResponse({"error": "Post not found"}, status=404)

@csrf_exempt
def create_post(request):
    if request.method == "POST":
        data = json.loads(request.body)
        title = data.get("title")
        content = data.get("content")
        post = Post.objects.create(title=title, content=content)
        return JsonResponse({"message": "Post created", "id": post.id})

@csrf_exempt
def delete_post(request, id):
    try:
        post = Post.objects.get(id=id)
        post.delete()
        return JsonResponse({"message": "Post deleted"})
    except Post.DoesNotExist:
        return JsonResponse({"error": "Post not found"}, status=404)
