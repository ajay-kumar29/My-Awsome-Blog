1. Installed third party package i.e "Whitenoise" and add this middleware in settings.py file :- 
>> 'whitenoise.middleware.WhiteNoiseMiddleware',
=> we use whitenoise a python lib, because when debug is FALSE i.e in production level-Django will not serve static files. 
   WhiteNoise allows Django to serve static files even when DEBUG=False. It will refer 'STATIC_ROOT' to look for static file.

2. Using the humanize app's naturaltime filter.

3. --> Added Django message framework:- to display message in template and using boostrap "alert" component
        >> from django.contrib import messages

   --> to change message tag name from 'ERROR' to 'danger', add changes in project 'settings.py' file.
    >> from django.contrib.messages import constants as messages

    MESSAGE_TAGS = {
    messages.ERROR: "danger",}

4. Created Custom filter :- because in django template we cant access dictionary value by dynamic key ("key agr varaible ho"),
thats why we create Custom filter which accept two argument i.e "dictionary" and "key" and returns the "value" corresponding to that key from dictionary.
        --> Created a Folder inside "Blog" APP -- 'templatetags'
        --> inside that folder created a empty file -- '__init__.py'
        --> created a python file named -- 'custom_filter.py'  (define the filter function).
        --> load this tag : {% load custom_filter %}  in your django template to use this filter.


