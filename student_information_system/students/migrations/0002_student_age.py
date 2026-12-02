from django.db import migrations, models


def add_sample_students(apps, schema_editor):
    Student = apps.get_model('students', 'Student')
    if Student.objects.exists():
        return

    records = [
        ('Maricar Garcia', 22, 'BIST', 'mbg@gmail.com'),
        ('Mia Shiela Grace Uson', 22, 'BSIT', 'mia@gmail.com'),
        ('Michelle Carino', 25, 'BSBA', 'mary@gmail.com'),
        ('Arlyn Deleon', 30, 'BTLED', 'henry@gmail.com'),
        ('Maricar Garcia', 30, 'BSIT', 'maricar@gmail.com'),
        ('Amira Eve', 17, 'BEED', 'amira2@gmail.com'),
        ('Francis Tagayon', 20, 'BSA', 'vashiti@gmail.com'),
        ('John Carlo', 35, 'BSA', 'carlo@gmail.com'),
        ('Michelle', 29, 'BSBA', 'michelle@gmail.com'),
        ('Naomi', 28, 'BSBA', 'naomi@gmail.com'),
    ]
    Student.objects.bulk_create([
        Student(name=name, age=age, course=course, email=email)
        for name, age, course, email in records
    ])


class Migration(migrations.Migration):
    dependencies = [
        ('students', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='student',
            name='age',
            field=models.PositiveSmallIntegerField(default=18),
        ),
        migrations.RunPython(add_sample_students, migrations.RunPython.noop),
    ]
