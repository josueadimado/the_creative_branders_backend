from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0013_masterclassinterest_phone_whatsapp"),
    ]

    operations = [
        migrations.AlterField(
            model_name="masterclassinterest",
            name="phone",
            field=models.CharField(blank=True, max_length=40),
        ),
        migrations.AlterField(
            model_name="masterclassinterest",
            name="whatsapp",
            field=models.CharField(blank=True, max_length=40),
        ),
    ]
