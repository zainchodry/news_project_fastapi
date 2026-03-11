from pydantic import BaseModel, ConfigDict, EmailStr


class UserBase(BaseModel):

    username: str
    email: EmailStr
    role: str


from pydantic import BaseModel, ConfigDict, EmailStr, constr


class UserCreate(BaseModel):
    # bcrypt has a 72-byte password limit; we enforce a similar maximum on the
    # string length here so validation occurs before any hashing is attempted.
    # We also require a minimum length for reasonable security.
    username: constr(strip_whitespace=True, min_length=3, max_length=50)
    email: EmailStr
    password: constr(min_length=8, max_length=72)
    role: str = "reader"


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str
    email: EmailStr
    role: str
    is_active: bool


class RegisterResponse(BaseModel):

    message: str
    user_id: int