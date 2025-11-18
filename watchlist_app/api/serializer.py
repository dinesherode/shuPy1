from rest_framework import serializers

from watchlist_app.models import   StreamPlatform, WatchList,Review
class ReviewSeializer(serializers.ModelSerializer):
     #review_user = serializers.PrimaryKeyRelatedField(read_only = True)
    review_user = serializers.StringRelatedField(read_only = True)
    class Meta:
        model = Review
#exclude so error wont raise if u dont give watchlist in JSON while posting
# but one major issue for GET also it wont display watchlist
        exclude = ('watchlist',)
        #fields = "__all__"

class WatchListSerializer(serializers.ModelSerializer):
    # to add fields not in model and views 
    # len_name = serializers.SerializerMethodField()
    # title , storyline , active, created 
    reviews = ReviewSeializer(many = True, read_only=True)
    class Meta:
        model = WatchList
        fields = "__all__"
        # fields = ['id','title','storyline']
        # exclude = ['title']
        
    # def get_len_name(self,object):
    #     length = len(object.title)
    #     return length
    
    def validate(self, data):
        if data['title'] == data['storyline']:
            raise serializers.ValidationError("Title and Description should be different!")
        else :
            return data
           
    def validate_title(self, value):
        if len(value) < 2 :
            raise serializers.ValidationError("title is too short")
        else:
            return value
        
class StreamPlatformSerializer(serializers.ModelSerializer):
    # watchlists = WatchListSerializer(many = True,read_only = True)
    #use __str__ from model
    # watchlists = serializers.StringRelatedField(many = True) 
    #watchlists = serializers.PrimaryKeyRelatedField(many = True, read_only = True)
    watchlists = serializers.HyperlinkedRelatedField( many=True, read_only=True,
        view_name='movie-detail'
    )
    
    class Meta:
        model = StreamPlatform
        fields = "__all__"


"""
def name_length(self, value):
        if len(value) < 2 :
            raise serializers.ValidationError("Name is too short")
        
class MovieSerializer(serializers.Serializer):
    
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(validators=[name_length])
    description = serializers.CharField()
    active = serializers.BooleanField()
    
    def create(self, validated_data):
        return Movie.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.description = validated_data.get('description', instance.description)
        instance.active = validated_data.get('active', instance.active)
        instance.save()
        print("MovieSerializer Update")
        return instance
    def validate(self, data):
        if data['title'] == data['description']:
            raise serializers.ValidationError("Title and Description should be different!")
        else :
            return data
        
        
    def validate_name(self, value):
        if len(value) < 2 :
            raise serializers.ValidationError("Name is too short")
        else:
            return value
            
        
        
    """