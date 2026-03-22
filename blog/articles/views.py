from django.shortcuts import render, redirect
from django.http import Http404
from .models import Article
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login

def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        form = {"username": username}

        if not username or not password:
            form["errors"] = "Все поля обязательны"
            return render(request, "login.html", {"form": form})

        user = authenticate(username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("archive")
        else:
            form["errors"] = "Неверный логин или пароль"
            return render(request, "login.html", {"form": form})

    return render(request, "login.html")


def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        form = {
            "username": username,
            "email": email,
        }

        if not username or not password:
            form["errors"] = "Все поля обязательны"
            return render(request, "registration.html", {"form": form})

        try:
            User.objects.get(username=username)
            form["errors"] = "Пользователь уже существует"
            return render(request, "registration.html", {"form": form})
        except User.DoesNotExist:
            pass

        User.objects.create_user(username=username, email=email, password=password)
        return redirect("login")

    return render(request, "registration.html")


def archive(request):
    posts = Article.objects.all()
    return render(request, 'archive.html', {'posts': posts})


def get_article(request, article_id):
    try:
        article = Article.objects.get(id=article_id)
    except Article.DoesNotExist:
        raise Http404

    return render(request, 'article.html', {'article': article})


def create_post(request):
    if request.user.is_anonymous:
        raise Http404

    if request.method == "POST":
        form = {
            'title': request.POST.get("title", "").strip(),
            'text': request.POST.get("text", "").strip()
        }

        if not form["title"] or not form["text"]:
            form["errors"] = "Не все поля заполнены"
            return render(request, 'create_post.html', {'form': form})

        if Article.objects.filter(title=form["title"]).exists():
            form["errors"] = "Статья с таким названием уже существует"
            return render(request, 'create_post.html', {'form': form})

        article = Article.objects.create(
            title=form["title"],
            text=form["text"],
            author=request.user
        )

        return redirect('get_article', article_id=article.id)

    return render(request, 'create_post.html', {})