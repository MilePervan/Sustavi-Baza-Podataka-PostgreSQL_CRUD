from django.db import models


class grad(models.Model):
    naziv_grada = models.CharField(max_length=100)
    class Meta:
        db_table = 'grad'

class korisnik(models.Model):
    korisnicko_ime = models.CharField(max_length=100)
    lozinka = models.CharField(max_length=100)
    ime = models.CharField(max_length=100)
    prezime = models.CharField(max_length=100)
    adresa = models.CharField(max_length=100)
    telefon = models.CharField(max_length=20)
    uloga = models.CharField(max_length=100)
    status = models.CharField(max_length=100)
    class Meta:
        db_table = 'korisnik'

class apartman(models.Model):
    naziv = models.CharField(max_length=100)
    adresa = models.CharField(max_length=100)
    grad = models.ForeignKey(grad, on_delete=models.CASCADE, db_column='id_grad_id')
    korisnik = models.ForeignKey(korisnik, on_delete=models.CASCADE, db_column='id_korisnik_id')
    broj_osoba = models.IntegerField()
    cijena = models.DecimalField(decimal_places=2, max_digits=10)
    status = models.CharField(max_length=100)
    class Meta:
        db_table = 'apartman'
    

class cijena(models.Model):
    datum_dolaska = models.DateField()
    datum_odlaska = models.DateField()
    cijena = models.DecimalField(decimal_places=2, max_digits=10)
    class Meta:
        db_table = 'cijena'

class ponuda(models.Model):
    datum_dolaska = models.DateField()
    datum_odlaska = models.DateField()
    status = models.CharField(max_length=100)
    poruka = models.TextField()
    class Meta:
        db_table = 'ponuda'

class recenzija(models.Model):
    ocjena = models.IntegerField()
    komentar = models.TextField()
    class Meta:
        db_table = 'recenzija'

class slika(models.Model):
    naziv_slike = models.CharField(max_length=100)
    class Meta:
        db_table = 'slika'