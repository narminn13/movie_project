from django.shortcuts import render, get_object_or_404, redirect
from .models import Movie, Review, Genre
from .forms import  ReviewForm


def movie_list(request):

    genre_id = request.GET.get('genre')

    if genre_id:
        movies = Movie.objects.filter(genre_id=genre_id)
    else:
        movies = Movie.objects.all()

    genres = Genre.objects.all()

    return render(request, 'movie_list.html', {
        'movies': movies,
        'genres': genres
    })


# 🎬 READ + ⭐ REVIEW CREATE
def movie_detail(request, id):
    movie = get_object_or_404(Movie, id=id)
    reviews = movie.review_set.all()

    if request.method == "POST":
        form = ReviewForm(request.POST)

        if form.is_valid():
            review = form.save(commit=False)
            review.movie = movie
            review.save()
            return redirect('movie_detail', id=movie.id)

    else:
        form = ReviewForm()

    return render(request, 'movie_detail.html', {
        'movie': movie,
        'reviews': reviews,
        'form': form
    })




# ✏️ UPDATE - review edit
def edit_review(request, id):
    review = get_object_or_404(Review, id=id)

    form = ReviewForm(request.POST or None, instance=review)

    if form.is_valid():
        form.save()
        return redirect('movie_detail', id=review.movie.id)

    return render(request, 'edit_review.html', {'form': form})


# 🗑 DELETE - review sil
def delete_review(request, id):
    review = get_object_or_404(Review, id=id)
    movie_id = review.movie.id

    if request.method == "POST":
        review.delete()
        return redirect('movie_detail', id=movie_id)

    return render(request, 'delete_review.html', {'review': review})