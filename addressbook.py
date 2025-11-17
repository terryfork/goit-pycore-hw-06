from collections import UserDict
import re

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

    def validator(self, val):
        return True

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, val):
        if self.validator(val):
            self._value = val
        else:
            raise ValueError(f"Invalid value for field {self.__class__.__name__}: {val}")


class Name(Field):
    def validator(self, name):
        return type(name) is str and len(name)>0

class Phone(Field):
    def validator(self, phone_str):
        return re.match(r"^\d{10}+$", phone_str) is not None


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        phone_obj = Phone(phone)
        self.phones.append(phone_obj)

    def edit_phone(self, phone_old, phone_new):
        for phone_obj in self.phones:
            if phone_obj.value == phone_old:
                phone_obj.value = phone_new
                break

    def find_phone(self, phone):
        for phone_obj in self.phones:
            if phone_obj.value == phone:
                return phone_obj

    def remove_phone(self, phone):
        for idx, phone_obj in enumerate(self.phones):
            if phone_obj.value == phone:
                del self.phones[idx]

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict):
    def add_record(self, rec):
        self.data[rec.name.value] = rec

    def find(self, name):
        if name in self.data:
            return self.data[name]
        else:
            return None

    def delete(self, name):
        if name in self.data:
            del self.data[name]
