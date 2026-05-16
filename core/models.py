from django.db import models
import re
# Create your models here.
class ParticipantList:
    def __init__(self, emails:list=None):
        if emails is None:
            self.__emails = []
            return
        self.emails = emails.copy()

    @staticmethod
    def isValid(email:str)-> bool:
        pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
        return bool(re.match(pattern, email))

    @property
    def emails(self):
        return self.__emails.copy()
    def add_email(self, email:str)->bool:
        if self.isValid(email):
            self.__emails.append(email)
            return True
        return False

    