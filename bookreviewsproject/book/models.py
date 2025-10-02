from django.db import models
from django.core.validators import RegexValidator
from django.core.validators import MinValueValidator, MaxValueValidator

class Publisher(models.Model):
    nama = models.CharField(max_length=250)
    alamat = models.TextField(blank=True,null=True)
    phone_regex = RegexValidator(regex=r'^\+?1?\d{9,15}$',message="min 8 digit")
    telpon = models.CharField(validators=[phone_regex], max_length=15, blank=True)
    email = models.EmailField(blank=True,null=True)
    
    def __str__(self) -> str:
        return self.nama
    
# Create your models here.
class Book(models.Model):
    judul = models.CharField(max_length=250)
    isbn = models.CharField(max_length=13)
    pengarang = models.CharField(max_length=250)
    sinopsis = models.TextField(blank=True,null=True) #null = DB, blank = form
    tanggal_rilis = models.DateField()
    jumlah_halaman = models.IntegerField()
    gambar = models.ImageField(upload_to='book/images/')
    publisher = models.ForeignKey(Publisher,on_delete = models.CASCADE,default=1)
    def __str__(self) -> str:
        return self.judul


class Review(models.Model):
    nama = models.CharField(max_length=100)  # Nama pengunjung
    keterangan = models.TextField(blank=True, null=True)  # Komentar review
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],  # Validasi 1-5
        help_text="Rating dari 1 sampai 5"
    )
    buku = models.ForeignKey('Book', on_delete=models.CASCADE, related_name="reviews")  # Relasi ke buku

    def __str__(self):
        return f"{self.nama} - {self.buku.judul} ({self.rating})"