# Copyright 2025 smahajkt
# 
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
# 
#     http://www.apache.org/licenses/LICENSE-2.0
# 
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import strawberry
import strawberry.django
from typing import List

from .models import Book as BookModel


@strawberry.django.type(BookModel)
class Book:
    id: strawberry.auto
    title: strawberry.auto


@strawberry.type
class Query:
    books: List[Book] = strawberry.django.field()


@strawberry.type
class Mutation:
    @strawberry.mutation
    def add_book(self, title: str) -> Book:
        book = BookModel.objects.create(title=title)
        return book
    
    @strawberry.mutation
    def delete_book(self, id: int) -> bool:
        try:
            book = BookModel.objects.get(id=id)
            book.delete()
            return True
        except BookModel.DoesNotExist:
            return False


schema = strawberry.Schema(query=Query, mutation=Mutation)