from django.shortcuts import render,get_object_or_404, redirect
from django.http import HttpResponse
from .models import Book,Review
# Create your views here.
def home(request):
    searchJudul = request.GET.get('judul')
    if searchJudul:
        books = Book.objects.filter(judul__icontains=searchJudul)
    else:
        books = Book.objects.all()
    return render(request,'home.html',{'searchJudul':searchJudul,'books':books})

def about(request):
    return render(request,'about.html')

def detail(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    reviews = book.reviews.all()

    if request.method == 'POST':
        nama = request.POST.get('nama')
        keterangan = request.POST.get('keterangan')
        rating = request.POST.get('rating')

        # Validasi manual
        if not nama or not rating:
            return render(request, 'detail.html', {
                'book': book,
                'reviews': reviews,
                'error': "Nama dan rating harus diisi!",
            })

        # Simpan review ke database
        Review.objects.create(
            nama=nama,
            keterangan=keterangan,
            rating=rating,
            buku=book
        )
        return redirect('detail', book_id=book.pk)

    context = {
        'book': book,
        'reviews': reviews,
    }
    return render(request, 'detail.html', context)
