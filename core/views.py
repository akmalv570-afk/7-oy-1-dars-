from django.shortcuts import render
from django.http import HttpRequest,HttpResponse
from django.views import View
from django.views.generic import TemplateView,ListView
from datetime import datetime
from .models import Book

# Create your views here.
class HelloView(View):
    def get(self,request):
        context = {'ism':'Akmal'}
        return render(request,'core/index.html',context)
    
    def post(self,request):
        return HttpResponse('Hello from Class-Based View!')
    
class HomePageView(TemplateView):
    template_name = 'core/home.html'
    
    def get_context_data(self, **kwargs):
        context =  super().get_context_data(**kwargs)
        # context['post_title'] = 'Welcome Home!'
        context['post_title'] = datetime.now()
        return context
    
class BookListView(ListView):
    model = Book
    template_name = 'core/book_list.html'
    context_object_name = 'books'

    def get_queryset(self):
        query_set =  super().get_queryset()
        author = self.request.GET.get('author')

        if author:
            filtered = query_set.filter(title__contains = author)
            if filtered.exists():
                return filtered
            else:
                return query_set
        
        return query_set
    


    




# # Create your views here.
# def index(request):
#     return render(request,'core/index.html')

# class IndexView(View):
#     def get(self,request):
#         return render(request,'core/index.html')
    
#     def post(self,request):
#         return HttpResponse('Postdan')
    
# class HomeView(TemplateView):
#     template_name='core/index.html'

#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         context['ism'] = 'Akmal'
#         return context

# class PostListView(ListView):
#     model = Post
#     template_name = 'core/index.html'
#     context_object_name = 'posts'
#     paginate_by = 2