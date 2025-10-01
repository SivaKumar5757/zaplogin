# from django.db import models
# from django.utils.timezone import now
# from zaplogin.models import Zapmusic_user
# class Playlist(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     name = models.CharField(max_length=255)
#     playlist_id = models.CharField(max_length=20, unique=True, blank=True, null=True)
#     owner = models.ForeignKey(Zapmusic_user, on_delete=models.CASCADE, related_name="playlists")
#     bio = models.TextField(blank=True, null=True)
#     picture = models.ImageField(upload_to='playlist_pics/', null=True, blank=True)
#     songs = models.JSONField(default=list)
#     is_public = models.BooleanField(default=True) 
#     created_at = models.DateTimeField(default=now)

#     class Meta:
#         db_table = 'zapmusic_playlist'

#     def save(self, *args, **kwargs):
#         if not self.playlist_id:
#             self.playlist_id = self.generate_unique_playlist_id()
#         super().save(*args, **kwargs)

#     @classmethod
#     def generate_unique_playlist_id(cls):
#         base_number = 17052006
#         playlist_count = cls.objects.count()  
#         new_playlist_id = str(base_number + playlist_count + 1)

#         while cls.objects.filter(playlist_id=new_playlist_id).exists():
#             playlist_count += 1
#             new_playlist_id = str(base_number + playlist_count + 1)
#         return new_playlist_id

#     def __str__(self):
#         return f"{self.name} by {self.owner.username}"
