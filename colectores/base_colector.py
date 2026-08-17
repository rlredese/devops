# colectores/base_colector.py
import json
import datetime
from abc import ABC, abstractmethod

class BaseColector(ABC):
    
    @abstractmethod
    def coletar(self):
        """Método que cada coletor deve implementar"""
        pass