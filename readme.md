<!--
 Copyright 2025 smahajkt
 
 Licensed under the Apache License, Version 2.0 (the "License");
 you may not use this file except in compliance with the License.
 You may obtain a copy of the License at
 
     http://www.apache.org/licenses/LICENSE-2.0
 
 Unless required by applicable law or agreed to in writing, software
 distributed under the License is distributed on an "AS IS" BASIS,
 WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 See the License for the specific language governing permissions and
 limitations under the License.
-->
From the project root (graphql-django-api):

python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser (Optional)
python manage.py runserver

if required run these again

python manage.py makemigrations
python manage.py migrate


Visit:

GraphQL IDE: http://127.0.0.1:8000/graphql

Admin: http://127.0.0.1:8000/admin


Queries : 

Query all books : 
{
  books {
    id
    title
  }
}

Add a book :
mutation {
  addBook(title: "Harry Potter") {
    id
    title
  }
}

