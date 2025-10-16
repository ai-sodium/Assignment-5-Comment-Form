from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'body']
    
    def clean_title(self):
        t = self.cleaned_data['title']
        if "test" in t.lower():
            raise forms.ValidationError("Title cannot contain the word 'test'.")
        if len(t) < 3:
            raise forms.ValidationError('Title too short.')
        return t
    

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('author_name', 'body')
        widgets = {
            'author_name': forms.TextInput(attrs={'placeholder': 'Your name'}),
            'body': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Write your comment...'}),
        }


    def clean_body(self):
        body = self.cleaned_data.get('body', '').strip()
        if len(body) < 5:
            raise forms.ValidationError("Comment is too short. Please write at least 5 characters.")
        return body
