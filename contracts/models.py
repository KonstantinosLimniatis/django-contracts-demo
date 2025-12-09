from django.db import models
from django.utils import timezone


class Partner(models.Model):
    """
    Συνεργάτης: φυσικό πρόσωπο ή οργανισμός.
    """
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    afm = models.CharField(max_length=15, blank=True, null=True)
    amka = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return self.name


class Project(models.Model):
    """
    Έργο στο οποίο ανήκει μια σύμβαση.
    """
    title = models.CharField(max_length=200)
    funding_agency = models.CharField(max_length=200, blank=True, null=True)
    system_code = models.CharField(max_length=50, blank=True, null=True)
    professor = models.CharField(max_length=150, blank=True, null=True)

    def __str__(self):
        return self.title


class Contract(models.Model):
    """
    Σύμβαση με ημερομηνίες και κατάσταση.
    """
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('delivered', 'Delivered'),
        ('expired', 'Expired'),
    ]

    title = models.CharField(max_length=200)
    partner = models.ForeignKey(Partner, on_delete=models.CASCADE)
    project = models.ForeignKey(Project, on_delete=models.SET_NULL, null=True)

    start_date = models.DateField(default=timezone.now)
    end_date = models.DateField()

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')

    def __str__(self):
        return self.title

    @property
    def is_expiring_soon(self):
        """
        Ελέγχει αν λήγει σε 30 μέρες.
        """
        days_left = (self.end_date - timezone.now().date()).days
        return days_left <= 30


class Deliverable(models.Model):
    """
    Παραδοτέο που συνδέεται με μία σύμβαση.
    """
    contract = models.ForeignKey(Contract, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    due_date = models.DateField()
    completed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} ({self.contract.title})"
