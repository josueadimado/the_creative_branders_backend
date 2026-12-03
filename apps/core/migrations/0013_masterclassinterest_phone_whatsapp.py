from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0012_masterclassinterest"),
    ]

    operations = [
        migrations.AddField(
            model_name="masterclassinterest",
            name="phone",
            field=models.CharField(default="", max_length=40),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="masterclassinterest",
            name="whatsapp",
            field=models.CharField(default="", max_length=40),
            preserve_default=False,
        ),
    ]
