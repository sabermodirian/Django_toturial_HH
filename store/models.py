from django.db import models
from django.utils.translation import gettext as _

# Create your models here.

class Product(models.Model):
    name = models.CharField(verbose_name= _("Name"), max_length=255)
    description = models.TextField(verbose_name=_("Description"))
    price = models.DecimalField(verbose_name=_("Price"), max_digits=10, decimal_places=3)
    create_at = models.DateTimeField(verbose_name=_("Created date "),  auto_now_add=True)
    modified_at= models.DateTimeField(verbose_name=_("Modified date"), auto_now=True) 