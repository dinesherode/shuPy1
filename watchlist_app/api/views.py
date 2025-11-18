from rest_framework import status, mixins , generics


from rest_framework.permissions import IsAuthenticated,  IsAuthenticatedOrReadOnly
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.views import APIView

from django.http import JsonResponse
from django.shortcuts import render

from watchlist_app.api.serializer import   StreamPlatformSerializer,WatchListSerializer,ReviewSeializer
from watchlist_app.models import  StreamPlatform, WatchList,  Review
from watchlist_app.api.permissions import AdminOrReadOnly,ReviewUserOrReadOnly

class ReviewCreate(generics.CreateAPIView):
    serializer_class = ReviewSeializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    # 403 forbidden {    "detail": "Authentication credentials were not provided."}
    def get_queryset(self):
        
        return Review.objects.all()
    def perform_create(self, serializer):
      
        
        pk = self.kwargs.get('pk')
        watchlist = WatchList.objects.get(pk=pk)
        user = self.request.user
        print(self.request.user)
        review_queryset = Review.objects.filter(watchlist=watchlist,review_user = user)
        if review_queryset.exists() :
            raise ValidationError('You have already reviewd this movie')
        # HTTP 400 Bad Request [
        # "You have already reviewd this movie"
        # ]
        serializer.save(watchlist = watchlist,review_user = user)
        # return super().perform_create(serializer)
    
    
class ReviewList( generics.ListAPIView):
    print("within ReviewList")
    serializer_class = ReviewSeializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def get_queryset(self):
        pk = self.kwargs['pk']
        return Review.objects.filter(watchlist=pk)
    
class ReviewDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSeializer
    permission_classes = [IsAuthenticated]
    # permission_classes = [AdminOrReadOnly]
    # permission_classes = [AdminOrReadOnly, ReviewUserOrReadOnly]

"""
class ReviewList( generics.ListCreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSeializer
    
class ReviewList(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSeializer
    def get(self,request, *args, **kwargs):
        return self.list(request, *args, **kwargs)
    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)
        
class ReviewDetail(mixins.RetrieveModelMixin, generics.GenericAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSeializer
    def get(self,request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)


   """
class StreamPlatformAV(APIView):
    def get(self,request):
        
        
        
        platform = StreamPlatform.objects.all()
        # context={'request': request} for serializers.HyperlinkedRelatedField(
        serializer = StreamPlatformSerializer(platform,many=True,context={'request': request})
        return Response(serializer.data)
    def post(self,request):
        serializer = StreamPlatformSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)

class StreamPlatformDetailAV(APIView):
    def get(self, request, pk):
        try:
            stream = StreamPlatform.objects.get(pk=pk)
        except StreamPlatform.DoesNotExist:
            return Response({'error:StreamPlatform not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = StreamPlatformSerializer(stream)
        return Response(serializer.data)
    def put(self,request,pk):
        stream = StreamPlatform.objects.get(pk=pk)        
        serializer = StreamPlatformSerializer(stream,request.data)
        if(serializer.is_valid()):
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors, status= status.HTTP_404_NOT_FOUND)
    def delete(self,request,pk):
        stream = StreamPlatform.objects.get(pk=pk)
        stream.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class WatchListAV(APIView):
    def get(self,request):
        movies = WatchList.objects.all()  
        serializer = WatchListSerializer(movies,many = True)
        return Response(serializer.data)
    def post(self, request):
        serializer = WatchListSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else :
            return Response(serializer.errors)
class WatchDetailAV(APIView):
    def get(self,request,pk):
 
        try:
            movie = WatchList.objects.get(pk=pk)
        except WatchList.DoesNotExist:
           return Response({'error:Movie not found'},status=status.HTTP_404_NOT_FOUND)
         
        serializer = WatchListSerializer(movie)
        return Response(serializer.data)
    def put(self,request,pk):
        movie = WatchList.objects.get(pk=pk)
        serializer = WatchListSerializer(movie,request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
    def delete(self, request, pk):
        movie = WatchList.objects.get(pk=pk)
        movie.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


"""

# Create your views here.
@api_view(['GET','POST'])
def movie_list(request):
    if request.method == 'GET':
        movies = WatchList.objects.all()  
        serializer = WatchListSerializer(movies,many = True)
        return Response(serializer.data)
    if request.method == 'POST':
        serializer = WatchListSerializer(data = request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else :
            return Response(serializer._errors)
    
    


@api_view(['GET','PUT','DELETE'])
def movie_details(request, pk):
    if request.method == 'GET':
        
        try:
            movie = Movie.objects.get(pk=pk)
        except Movie.DoesNotExist:
           return Response({'eroor:Movie not found'},status=status.HTTP_404_NOT_FOUND)
         
        serializer = WatchListSerializer(movie)
        return Response(serializer.data)
    if request.method == 'PUT':
        movie = Movie.objects.get(pk=pk)
        serializer = WatchListSerializer(movie,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    if request.method == 'DELETE':
        movie = Movie.objects.get(pk)
        movie.delete()
        return Response(status= status.HTTP_204_NO_CONTENT)
        
        """