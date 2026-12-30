from django.db import models
from django.conf import settings


class ChatConversation(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.DO_NOTHING,
        related_name="chat_conversations"
    )

    assigned_admin_id = models.BigIntegerField(
        null=True,
        blank=True
    )

    category = models.CharField(
        max_length=30,
        default="other"
    )

    subject = models.CharField(max_length=150)

    status = models.CharField(
        max_length=20,
        default="open"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    closed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    class Meta:
        db_table = "chat_conversations"

        indexes = [
            models.Index(
                fields=["status", "updated_at"],
                name="chat_status_updated_idx"
            ),
            models.Index(
                fields=["user", "updated_at"],
                name="chat_user_updated_idx"
            ),
        ]

    def __str__(self):
        return f"Conversation {self.id} - {self.user}"

class ChatMessage(models.Model):

    conversation = models.ForeignKey(
        ChatConversation,
        on_delete=models.DO_NOTHING,
        related_name="messages"
    )

    sender_type = models.CharField(max_length=10)

    sender_id = models.BigIntegerField()

    body = models.TextField(
        null=True,
        blank=True
    )

    image_url = models.TextField(
        null=True,
        blank=True
    )

    is_read = models.BooleanField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "chat_messages"

        indexes = [
            models.Index(
                fields=["conversation", "created_at"],
                name="chat_conv_created_idx"
            ),
        ]

    def __str__(self):
        return f"{self.sender_type} - Message {self.id}"
