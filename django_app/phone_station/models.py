from django.db import models


class Client(models.Model):
    """Clients table."""
    client_id = models.AutoField(primary_key=True, db_column="client_id")
    client_type = models.CharField(max_length=20)  # фізична особа / відомство
    address = models.TextField()
    last_name = models.CharField(max_length=50)
    first_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=50)

    class Meta:
        db_table = "clients"
        managed = False  # do not let Django create/alter this table

    def __str__(self) -> str:
        return f"{self.last_name} {self.first_name}"


class Tariff(models.Model):
    """Tariffs table."""
    tariff_id = models.AutoField(primary_key=True, db_column="tariff_id")
    call_type = models.CharField(max_length=20)  # внутрішній / міжміський / мобільний
    price_per_minute = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = "tariffs"
        managed = False

    def __str__(self) -> str:
        return f"{self.call_type} ({self.price_per_minute} грн/хв)"


class Phone(models.Model):
    """Phones table."""
    phone_number = models.CharField(primary_key=True, max_length=20, db_column="phone_number")
    client = models.ForeignKey(
        Client,
        on_delete=models.CASCADE,
        db_column="client_id",
        related_name="phones",
    )

    class Meta:
        db_table = "phones"
        managed = False

    def __str__(self) -> str:
        return f"{self.phone_number} ({self.client})"


class Call(models.Model):
    """Calls table."""
    call_id = models.AutoField(primary_key=True, db_column="call_id")
    call_date = models.DateField(db_column="call_date")
    phone = models.ForeignKey(
        Phone,
        on_delete=models.CASCADE,
        db_column="phone_number",
        related_name="calls",
    )
    minutes = models.IntegerField()
    tariff = models.ForeignKey(
        Tariff,
        on_delete=models.CASCADE,
        db_column="tariff_id",
        related_name="calls",
    )

    class Meta:
        db_table = "calls"
        managed = False

    def __str__(self) -> str:
        return f"{self.call_date} {self.phone} {self.minutes} хв"
