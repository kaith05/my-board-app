from django.shortcuts import render, redirect
from .models import Post

def board_index(request):
    # フォームからデータが送られてきた時（投稿ボタンが押された時）
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        image = request.FILES.get('image')  # 画像は FILES から取得するのがミソ！
        
        # データベースに保存
        Post.objects.create(title=title, content=content, image=image)
        return redirect('board_index')

    # 普通に画面を開いた時は、新しい順（降順）に並べ替えて取得
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'boards/index.html', {'posts': posts})