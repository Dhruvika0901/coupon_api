from fastapi import FastAPI, Depends, status, HTTPException
from . import schemas,models
from .database import engine,SessionLocal
from sqlalchemy.orm import Session

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

# Dependency for DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



# @app.post("/blog", response_model=schemas.BlogDetail,status_code=status.HTTP_201_CREATED)
# def create_blog(request: schemas.BlogDetail, db: Session = Depends(get_db)):
#     new_blog = models.BlogDetail(
#         title=request.title,
#         author=request.author,
#         body=request.body
#     )
#     db.add(new_blog)
#     db.commit()
#     db.refresh(new_blog)
#     return new_blog

@app.post("/coupon", response_model=schemas.CouponDetail,status_code=status.HTTP_201_CREATED)
def create_coupon(request: schemas.CouponDetail, db: Session = Depends(get_db)):
    new_coupon = models.Coupon(
        coupon_code = request.coupon_code,
        description = request.description,
        coupon_type = request.coupon_type,
        discount_value = request.discount_value,
        min_cap = request.min_cap,
        max_cap = request.max_cap,
        start_date = request.start_date,
        end_date = request.end_date,
        coupon_metadata = request.coupon_metadata
    )
    db.add(new_coupon)
    db.commit()
    db.refresh(new_coupon)
    return new_coupon

# @app.delete('/blog/{id}',status_code=status.HTTP_204_NO_CONTENT)
# def delete_Id(id : int, db: Session = Depends(get_db)):
#     blog = db.query(models.BlogDetail).filter(models.BlogDetail.id == id)   
    
#     if not blog.first():
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Blog with id {id} not found"
#         )
    
#     blog.delete(synchronize_session=False)
#     db.commit()
#     return 'deleted successfully'

@app.delete('/coupon/{id}',status_code=status.HTTP_204_NO_CONTENT)
def delete_Id(id : int, db: Session = Depends(get_db)):
    coupons = db.query(models.Coupon).filter(models.Coupon.id == id)   
    
    if not coupons.first():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Coupon_Id {id} not found"
        )
    
    coupons.delete(synchronize_session=False)
    db.commit()
    return 'deleted successfully'


# @app.put("/blog/{id}", response_model=schemas.BlogDetail)
# def update_blog(id: int, request: schemas.BlogBase, db: Session = Depends(get_db)):
#     blog = db.query(models.BlogDetail).filter(models.BlogDetail.id == id).first()
    
#     if not blog:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Blog with id {id} not found"
#         )

#     try:
#         blog.title = request.title
#         blog.author = request.author
#         blog.body = request.body

#         db.commit()       
#         db.refresh(blog)  
#     except Exception as e:
#         db.rollback()     
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail=f"Could not update blog: {str(e)}"
#         )

#     return blog

@app.put("/coupon/{id}", response_model=schemas.CouponDetail)
def update_coupon(id: int, request: schemas.CouponBase, db: Session = Depends(get_db)):
    coupon = db.query(models.Coupon).filter(models.Coupon.id == id).first()

    if not coupon:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Coupon with id {id} not found"
        )

    try:
        coupon.coupon_code = request.coupon_code
        coupon.description = request.description
        coupon.coupon_type = request.coupon_type
        coupon.discount_value = request.discount_value
        coupon.min_cap = request.min_cap
        coupon.max_cap = request.max_cap
        coupon.start_date = request.start_date
        coupon.end_date = request.end_date
        coupon.coupon_metadata = request.coupon_metadata

        db.commit()
        db.refresh(coupon)

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Could not update coupon: {str(e)}"
        )

    return coupon



# @app.get('/blog')
# def all_blog(db: Session = Depends(get_db)):
#     blogs = db.query(models.BlogDetail).all()
#     return blogs

@app.get('/coupon')
def all_coupon(db: Session = Depends(get_db)):
    coupons = db.query(models.Coupon).all()
    return coupons



# @app.get('/blog/{id}',status_code=status.HTTP_200_OK)
# def show_Id(id = int, db: Session = Depends(get_db)):
#     blog = db.query(models.BlogDetail).filter(models.BlogDetail.id == id).first()
#     if not blog:
#         raise HTTPException(
#             status_code = status.HTTP_404_NOT_FOUND,
#             detail=f"BlogId {id} not found"  
#         )
    
#     return blog

@app.get('/coupon/{id}',status_code=status.HTTP_200_OK)
def show_Id(id = int, db: Session = Depends(get_db)):
    coupons = db.query(models.Coupon).filter(models.Coupon.id == id).first()
    if not coupons:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail=f"Coupon_Id {id} not found"  
        )
    
    return coupons