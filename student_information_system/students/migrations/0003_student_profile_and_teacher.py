from django.db import migrations, models

COURSE_CHOICES = [
    ('BSIT', 'BS Information Technology'),
    ('BSCS', 'BS Computer Science'),
    ('BSBA', 'BS Business Administration'),
    ('BEED', 'Bachelor of Elementary Education'),
    ('BTLED', 'Bachelor of Technology and Livelihood Education'),
    ('BSA', 'BS Accountancy'),
]


def forwards_convert_students(apps, schema_editor):
    """Keep existing records while moving to the Module 8 field layout."""
    Student = apps.get_model('students', 'Student')

    counter = 0
    for student in Student.objects.order_by('id'):
        counter += 1

        parts = (student.name or '').strip().split()
        first_name = parts[0] if parts else 'Unknown'
        last_name = ' '.join(parts[1:]) if len(parts) > 1 else ''

        course = (student.course or '').strip().upper()
        if course == 'BIST':  # fix the typo present in the sample data
            course = 'BSIT'
        valid_courses = {value for value, _label in COURSE_CHOICES}
        if course not in valid_courses:
            course = 'BSIT'

        student.student_id = f'2026-{counter:03d}'
        student.first_name = first_name
        student.last_name = last_name
        student.course = course
        student.year_level = 1
        student.save(
            update_fields=[
                'student_id',
                'first_name',
                'last_name',
                'course',
                'year_level',
            ]
        )


def seed_teachers(apps, schema_editor):
    Teacher = apps.get_model('students', 'Teacher')
    if Teacher.objects.exists():
        return

    Teacher.objects.bulk_create([
        Teacher(
            employee_id='EMP-001',
            first_name='Napoleon',
            last_name='Camus',
            email='naps@example.com',
            department='College of Computer Studies',
            position='Instructor',
        ),
        Teacher(
            employee_id='EMP-002',
            first_name='Jose',
            last_name='Cruz',
            email='jose.cruz@gmail.com',
            department='College of Business Administration',
            position='Assistant Professor',
        ),
        Teacher(
            employee_id='EMP-003',
            first_name='Ana',
            last_name='Lopez',
            email='ana.lopez@gmail.com',
            department='College of Education',
            position='Instructor',
        ),
    ])


class Migration(migrations.Migration):

    dependencies = [
        ('students', '0002_student_age'),
    ]

    operations = [
        migrations.AddField(
            model_name='student',
            name='student_id',
            field=models.CharField(blank=True, max_length=20, null=True),
        ),
        migrations.AddField(
            model_name='student',
            name='first_name',
            field=models.CharField(default='', max_length=100),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='student',
            name='last_name',
            field=models.CharField(default='', max_length=100),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='student',
            name='year_level',
            field=models.PositiveSmallIntegerField(default=1),
        ),
        migrations.RunPython(forwards_convert_students, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='student',
            name='student_id',
            field=models.CharField(max_length=20, unique=True),
        ),
        migrations.AlterField(
            model_name='student',
            name='first_name',
            field=models.CharField(max_length=100),
        ),
        migrations.AlterField(
            model_name='student',
            name='last_name',
            field=models.CharField(max_length=100),
        ),
        migrations.AlterField(
            model_name='student',
            name='course',
            field=models.CharField(choices=COURSE_CHOICES, max_length=100),
        ),
        migrations.AlterField(
            model_name='student',
            name='email',
            field=models.EmailField(max_length=254),
        ),
        migrations.RemoveField(
            model_name='student',
            name='name',
        ),
        migrations.RemoveField(
            model_name='student',
            name='age',
        ),
        migrations.AlterModelOptions(
            name='student',
            options={'ordering': ['student_id']},
        ),
        migrations.CreateModel(
            name='Teacher',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('employee_id', models.CharField(max_length=20, unique=True)),
                ('first_name', models.CharField(max_length=100)),
                ('last_name', models.CharField(max_length=100)),
                ('email', models.EmailField(max_length=254)),
                ('department', models.CharField(max_length=100)),
                ('position', models.CharField(max_length=100)),
            ],
            options={
                'ordering': ['last_name', 'first_name'],
            },
        ),
        migrations.RunPython(seed_teachers, migrations.RunPython.noop),
    ]
