from typing import Dict, Any, Union

from exceptions.general_exceptions import FieldIsIncorrectLengthException, FieldIsNotTypeException, FieldIsRequiredException


def is_key_in_dict(key: str, dict: Dict[Any, Any]):
    if key not in dict:
        raise FieldIsRequiredException(key)
    return dict[key]
    
def is_object_type(object: Any, name: str, instance, type: str):
    if not isinstance(object, instance):
        raise FieldIsNotTypeException(name, type)

def has_string_correct_length(name: str, length: int, min: int = None, max: int = None):
    if min and length < min:
        raise FieldIsIncorrectLengthException(name, 'least', min)
    if max and length > max:
        raise FieldIsIncorrectLengthException(name, 'most', max)