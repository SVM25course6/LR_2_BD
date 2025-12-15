from django.core.exceptions import ValidationError

def validate_no_spam(value):
    forbidden_words = ['спам', 'реклама', 'рассылка']
    if any(word in value.lower() for word in forbidden_words):
        raise ValidationError(
            'Текст содержит запрещённые слова: спам, реклама, рассылка.',
            params={'value': value},
        )