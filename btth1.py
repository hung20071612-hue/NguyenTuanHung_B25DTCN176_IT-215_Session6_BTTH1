from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class CourseCreate(BaseModel):
    code: str
    name: str = Field(..., min_length=1)
    duration: int = Field(..., gt=0)
    fee: float = Field(..., ge=0)

@app.post("/courses", status_code=201)
def create_course(course: CourseCreate):
    for c in courses:
        if c["code"] == course.code:
            raise HTTPException(status_code=400, detail="code không được trùng")

    new_id = len(courses) + 1
    new_course = {
        "id": new_id,
        "code": course.code,
        "name": course.name,
        "duration": course.duration,
        "fee": course.fee
    }
    courses.append(new_course)
    return {
        "message": "Thêm khóa học thành công",
        "data": new_course
    }

@app.get("/courses")
def get_courses(keyword: str = None, min_fee: float = None, max_fee: float = None):
    result = []
    for c in courses:
        result.append(c)
    if keyword is not None:
        course_list = []
        for c in result:
            if keyword.lower() in c["name"].lower() or keyword.lower() in c["code"].lower():
                course_list.append(c)
        result = course_list

    if min_fee is not None:
        course_list = []
        for c in result:
            if c["fee"] >= min_fee:
                course_list.append(c)
        result = course_list

    if max_fee is not None:
        course_list = []
        for c in result:
            if c["fee"] <= max_fee:
                course_list.append(c)
        result = course_list
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": result
    }

@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    course_found = None
    for c in courses:
        if c["id"] == course_id:
            course_found = c
    if course_found is None:
        raise HTTPException(status_code=404, detail="Course not found")
    return {
        "message": "Lấy chi tiết khóa học thành công",
        "data": course_found
    }

@app.put("/courses/{course_id}")
def update_course(course_id: int, course: CourseCreate):
    course_found = None
    for c in courses:
        if c["id"] == course_id:
            course_found = c
    if course_found is None:
        raise HTTPException(status_code=404, detail="Course not found")
    for c in courses:
        if c["code"] == course.code and c["id"] != course_id:
            raise HTTPException(status_code=400, detail="code không được trùng")
    course_found["code"] = course.code
    course_found["name"] = course.name
    course_found["duration"] = course.duration
    course_found["fee"] = course.fee
    return {
        "message": "Cập nhật khóa học thành công",
        "data": course_found
    }


@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    course_found = None
    for c in courses:
        if c["id"] == course_id:
            course_found = c

    if course_found is None:
        raise HTTPException(status_code=404, detail="Course not found")

    courses.remove(course_found)

    return {
        "message": "Xóa khóa học thành công",
        "data": course_found
    }