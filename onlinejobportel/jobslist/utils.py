from django.utils.text import slugify
import uuid
def slug_create(slug_final):
    from .models import Job_Post_Card
    slug_final = slugify(slug_final)
    while(Job_Post_Card.objects.filter(slug=slug_final).exists()):
        slug_final = f"{slugify(slug_final)}-{str(uuid.uuid4())[:4]}"
    
    return slug_final