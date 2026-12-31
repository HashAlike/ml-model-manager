import pytest

from ml_model_manager.config import create_config



name = "RandomForest"
description = "Sales prediction"
parameters = {"n_estimators": 100}

expected = {
    "name": "RandomForest",
    "description": "Sales prediction",
    "parameters": {"n_estimators": 100}
}


def test_create():
    result = create_config(name, description, parameters)

    assert result == expected

def test_invalid_name():
    with pytest.raises(TypeError):
        create_config(
            name=123,
            description="Sales prediction",
            parameters={"n_estimators": 100}
        )


def test_invalid_description():
    with pytest.raises(TypeError):
        create_config(
            name= "name",
            description= 456,
            parameters={"n_estimators": 100}
        )


def test_invalid_parameters():
    with pytest.raises(TypeError):
        create_config(
            name= "name",
            description= "ml_modeling",
            parameters= ["deneme","seni"]
        )


def test_empty_name():
    with pytest.raises(ValueError):
        create_config(
            name= "",
            description= "deneme",
            parameters={"n_estimators": 100}
        )




def test_whitespace_name():
    with pytest.raises(ValueError):
        create_config(
            name= "   ",
            description= "deneme",
            parameters={"n_estimators": 100}
        )


def test_empty_description():
    with pytest.raises(ValueError):
        create_config(
            name= "name",
            description="",
            parameters= {"n_estimators": 100}
        )



def test_whitespace_description():
    with pytest.raises(ValueError):
        create_config(
            name= "name",
            description="    ",
            parameters= {"n_estimators": 100}
        )