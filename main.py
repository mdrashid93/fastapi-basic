from fastapi import FastAPI,Request
from data import products
from dtos import ProductDTO
app=FastAPI()

@app.get("/products")
def get_products():
    return products


#path params
#whenever we have to pass fixed value to use path param it can be 2 or 1
@app.get("/product/{product_id}")
def home(product_id:int):
#if product with id return product else return error message
    for oneproduct in products:
        if oneproduct.get("id")==product_id:
              return oneproduct
    return {
        "error":"product not found for this id"
    }
    
# #query params
# @app.get("/greet")
# def greet_user():
#     return "hello.."

#whenever we have to pass n number of value to use 
# query it can be 1,2,3,4,5,6 multiple ,100,500 by request
# suppose to pass 100 params then what we have to do request
# @app.get("/greet")
# def greet_users(name:str,age:int):
#     return {
#         "greet":f"hello{name}, how are you and your age is.{age}"
#     }

@app.get("/greet")
def greet_users(request:Request):
    query_params=dict(request.query_params)
   
    return {
         "greet":f"hello{query_params.get("name")},your age is{query_params.get("age")}"
    }
    
#different type of http methods

@app.post("/create_product")
def create_product(product_data:ProductDTO):
    product_data=product_data.model_dump()
    products.append(product_data)
    
    return {"status:":"product created successfully...","data":products}

#pydantic - data type define data validation
#model_dump is pydantic method which convert object to dict

# @app.post("/ct")
# def cd(data:ProductDTO):
#     data=data.model_dump()
#     products.append(data)
#     return {"data":products}

@app.put("/update/{product_id}")
def update_product(product_data:ProductDTO,product_id:int):
    for index,oneProduct in enumerate(products):
        if oneProduct.get("id")==product_id:  
                  products[index]=product_data.model_dump()
                  return {"status":"product updated succssfuly","proudct":product_data}
    return {"product not found for this id"}    
    
@app.delete("/delete_product/{product_id}")    
def delete_product(product_id:int):
    for index,oneProduct in enumerate(products):
        if oneProduct.get("id")==product_id: 
            deleted_product=products.pop(index)
            return {"status":"product deleted successsfuly..","product":deleted_product}
    return {
        "product not found"
    }