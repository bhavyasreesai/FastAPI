#An API acts as a communication interface between two software applications.
#A GET request is an HTTP method used to retrieve data from a server.
from typing import Optional
from fastapi import FastAPI,Response, status, HTTPException
from fastapi.params import Body
from pydantic import BaseModel
from random import randrange

app = FastAPI()

class post(BaseModel):
    title:str
    content:str
    published:bool=True
    rating:Optional[int]=None

my_posts=[{"title":"title of post 1","content":"content of post1" , "id":1},{"title":"favorite foods","content":"I like pizza","id":2}]




def find_posts(id):
    for p in my_posts:
        if p["id"]==id:
            return p


def find_index_posts(id):
    for i , p in enumerate(my_posts):
        if p['id']==id:
            return i



#request Get method url : "/"

@app.get("/a")
def root():
    return {"message": "welcome to my api!!!"}

@app.get("/posts")
def get_posts():

    return{"data":my_posts }

@app.post("/createposts",status_code=status.HTTP_201_CREATED)
def create_posts(new_type_post:post):
    post_dict=new_type_post.dict()
    post_dict["id"] = randrange(0, 1000000)
    my_posts.append(post_dict)
    return{
       "data": new_type_post    }

@app.get("/posts/{id}")
def get_posts(id:int,response:Response):
    post=find_posts(id)
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id : {id} was not found")
        #response.status_code=status.HTTP_404_NOT_FOUND
        #return{'message':f"post with id {id} was not found"}
    return { " post_detail":post}


@app.delete ("/posts/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int):
    #logic to delete a post
    #find index in array that has requried ID 
    #my_posts.pop(index) 
    index=find_index_posts(id)

    if index==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id : {id} does not exist")


    my_posts.pop(index)
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@app.put("/posts/{id}")
def update_post(id:int,posts:post):
    index=find_index_posts(id)
    
    if index==None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id : {id} does not exist")
    post_dict=posts.dict()
    post_dict["id"]=id
    my_posts[index]=post_dict
    return{"dict":post_dict}
