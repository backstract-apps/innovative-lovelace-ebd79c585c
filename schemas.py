from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    timezone: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    timezone: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Lists(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_code: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadLists(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_code: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    list_id: Optional[int]=None
    title: Optional[str]=None
    due_date_dt: Optional[Any]=None
    priority: Optional[str]=None
    is_completed: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadTasks(BaseModel):
    list_id: Optional[int]=None
    title: Optional[str]=None
    due_date_dt: Optional[Any]=None
    priority: Optional[str]=None
    is_completed: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    timezone: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    list_id: Optional[int]=None
    title: Optional[str]=None
    due_date_dt: Optional[str]=None
    priority: Optional[str]=None
    is_completed: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLists(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_code: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    timezone: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: int = Field(...)
    list_id: Optional[int]=None
    title: Optional[str]=None
    due_date_dt: Optional[str]=None
    priority: Optional[str]=None
    is_completed: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutListsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_code: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetListsIdQueryParams(BaseModel):
    """Query parameter validation for get_lists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteListsIdQueryParams(BaseModel):
    """Query parameter validation for delete_lists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
