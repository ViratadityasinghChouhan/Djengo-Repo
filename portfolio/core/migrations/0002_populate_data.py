from django.db import migrations


def populate_data(apps, schema_editor):
    Skill = apps.get_model('core', 'Skill')
    Project = apps.get_model('core', 'Project')
    Certificate = apps.get_model('core', 'Certificate')
    Achievement = apps.get_model('core', 'Achievement')

    skills_data = [
        # Languages
        ('C++', 'languages', 90, 1),
        ('Python', 'languages', 85, 2),
        ('C', 'languages', 80, 3),
        # Cloud/DevOps
        ('Azure', 'cloud', 85, 1),
        ('AWS', 'cloud', 88, 2),
        ('Docker', 'cloud', 75, 3),
        ('Linux', 'cloud', 82, 4),
        ('Git/GitHub', 'cloud', 90, 5),
        # Databases
        ('MySQL', 'database', 78, 1),
        # Tools
        ('VMware', 'tools', 70, 1),
        ('Ubuntu', 'tools', 82, 2),
    ]
    for name, cat, prof, order in skills_data:
        Skill.objects.create(name=name, category=cat, proficiency=prof, order=order)

    Project.objects.create(
        title='Azure Static Website Hosting',
        description='Hosted a static website on Microsoft Azure using Azure Storage Static Website feature. Configured cloud-based hosting with public access and managed deployment through Azure Portal.',
        tech_used='Microsoft Azure, Azure Storage Account, Static Website Hosting, HTML, CSS, GitHub',
        date='Jul 2026',
        order=1,
    )
    Project.objects.create(
        title='Static Website Hosting using AWS S3 + CloudFront',
        description='Hosted a static website using AWS S3 and CloudFront with public access and optimized delivery. Configured S3 bucket policy and implemented CloudFront caching with HTTPS support.',
        tech_used='AWS S3, CloudFront, IAM, HTTPS',
        date='Jul 2025',
        order=2,
    )

    certs = [
        ('Python Basics', 'University of Michigan | Coursera', 'May 2026'),
        ('AWS Academy Graduate – Cloud Architecting', 'AWS', 'Dec 2025'),
        ('Object Oriented Programming', 'Iamneo Colab', 'Dec 2024'),
        ('Data Structures and Algorithms', 'Iamneo Colab', 'Dec 2024'),
        ('Computer Programming', 'Iamneo Colab', 'May 2024'),
    ]
    for title, issuer, date in certs:
        Certificate.objects.create(title=title, issuer=issuer, date=date)

    Achievement.objects.create(
        title='Patent proposal selected by RDC for official patent filing process',
        date='Oct 2025'
    )
    Achievement.objects.create(
        title='Participated in Code-a-Haunt (LPU) – Earned participation certificate for solving coding challenges',
        date='Mar 2024'
    )


def remove_data(apps, schema_editor):
    for model_name in ['Skill', 'Project', 'Certificate', 'Achievement']:
        apps.get_model('core', model_name).objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [
        ('core', '0001_initial'),
    ]
    operations = [
        migrations.RunPython(populate_data, remove_data),
    ]
